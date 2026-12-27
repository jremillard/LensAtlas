"""US8270090B2/example-5: zoom lens, 12 elements, 5.06 to 17.42 mm, f/3.53 to 5.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d7, d12, d15, d18
    1: (5.06, 3.53, 40.39, 0.6, 9.64, 6.52, 1.51),
    2: (9.4, 4.36, None, 6.19, 4.05, 4.49, 3.54),
    3: (17.42, 5.05, None, 9.73, 0.5, 2.05, 5.99),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -1.12745e-04, 1.63754e-06, -7.60798e-08, 2.26275e-09),
    6: (0.0, 2.64442e-04, -4.25493e-06, 0.0, 0.0),
    7: (0.0, -1.66605e-05, 7.56969e-07, -4.90942e-08, 1.9041e-09),
    13: (0.0, -1.63972e-04, -8.11604e-05, 1.51106e-05, -8.36047e-07),
    14: (0.0, 9.51043e-05, -9.47965e-05, 1.78131e-05, -1.00149e-06),
    16: (0.0, -3.56969e-04, -1.93641e-05, 2.58109e-06, -1.18322e-07),
}  # fmt: skip


def rows(d7, d12, d15, d18):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (47.576, 0.8, (2.00069, 25.46)),  # 1
        (9.865, 2.12, None),
        (INF, 8.1, (2.00069, 25.46)),
        (INF, 0.2, None),
        (14.509, 0.5, (1.68893, 31.16)),  # 5
        (16.229, 2.7, (1.76802, 49.24)),
        (-22.201, d7, None),
        (57.0, 0.5, (1.883, 40.76)),
        (6.9, 1.04, None),
        (-13.215, 0.45, (1.883, 40.76)),  # 10
        (8.234, 1.13, (1.92286, 20.88)),
        (-9043.884, d12, None),
        (9.884, 1.51, (1.62299, 58.12)),
        (-31.235, 1.0, None),
        (INF, d15, None),  # 15: stop
        (9.047, 2.39, (1.62299, 58.12)),
        (-7.416, 0.54, (1.92286, 20.88)),
        (-11.778, d18, None),
        (-67.084, 0.5, (2.0033, 28.27)),
        (4.329, 2.38, (1.51633, 64.14)),  # 20
        (12.252, 0.99, None),
        (13.483, 1.79, (1.84666, 23.78)),
        (-405.338, 4.51, None),
        (INF, 0.5, (1.5168, 64.2)),
        (INF, 0.5, None),  # 25
        (INF, 0.5, (1.5168, 64.2)),
        (INF, 0.37, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8270090B2/example-5")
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
    # From surface 23, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[22:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
