"""US8432464B2/example-2: zoom lens, 13 elements, 5.13 to 49.01 mm, f/3.89 to 6.81. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d8, d13, d16, d19
    1: (5.13, 3.89, 40.72, 1.0, 15.05, 6.98, 4.2),
    2: (15.62, 5.69, None, 9.5, 6.54, 3.23, 8.11),
    3: (49.01, 6.81, None, 15.56, 0.5, 2.6, 8.56),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, 5.06395e-06, 7.51622e-08, 1.38532e-09, -6.90374e-12),
    6: (0.0, -6.23781e-06, -3.50013e-08, 1.35599e-09, -1.27928e-24),
    7: (0.0, -2.62339e-05, -1.8364e-07, 1.11207e-13, 7.84124e-26),
    9: (-0.059, 7.5013e-04, 1.44278e-05, -5.98152e-07, -9.09258e-26),
    10: (0.0, -2.11408e-04, 2.12777e-05, -3.47033e-07, -3.6835e-25),
    14: (1.852, -3.47949e-04, -7.39738e-06, 1.51684e-07, 1.93639e-26),
    15: (2.759, 6.04137e-05, -4.24405e-06, 3.64538e-07, 2.56493e-26),
    17: (-2.277, -1.63104e-04, 1.89728e-07, 3.17801e-07, -5.84793e-25),
}  # fmt: skip


def rows(d8, d13, d16, d19):
    """Surfaces 1 to 29: radius, thickness, (index, Abbe number)."""
    return [
        (85.127, 0.5, (2.00069, 25.46)),  # 1
        (14.313, 2.6, None),
        (INF, 12.0, (1.90366, 31.32)),
        (INF, 0.21, None),
        (-225.691, 1.59, (1.7432, 49.34)),  # 5
        (-21.762, 0.2, None),
        (14.439, 2.9, (1.497, 81.54)),
        (-44.212, d8, None),
        (-8.11, 0.3, (1.902, 25.1)),
        (9.442, 0.5, None),  # 10
        (13.99, 2.16, (1.94595, 17.98)),
        (-7.826, 0.3, (1.883, 40.76)),
        (14.833, d13, None),
        (10.087, 1.6, (1.61881, 63.85)),
        (-62.72, 0.2, None),  # 15
        (INF, d16, None),  # 16: stop
        (15.018, 3.03, (1.497, 81.54)),
        (-5.518, 0.3, (1.85026, 32.27)),
        (-8.771, d19, None),
        (-90.962, 0.3, (2.00069, 25.46)),  # 20
        (4.387, 2.74, (1.51633, 64.14)),
        (55.476, 5.55, None),
        (27.971, 0.3, (1.788, 47.37)),
        (13.293, 2.45, (2.00178, 19.32)),
        (-21.675, 0.2, None),  # 25
        (INF, 0.5, (1.5488, 67)),
        (INF, 0.5, None),
        (INF, 0.5, (1.5168, 64.2)),
        (INF, 0.37, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8432464B2/example-2")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^2
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == STOP,
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
for position, (focal, f_number, angle, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    # From surface 25, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[24:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
