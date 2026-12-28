"""US8314996B2/embodiment-2: zoom lens, 11 elements, 5.13 to 58.49 mm, f/3.43 to 5.72. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d5, d11, d18, d21
    1: (5.13, 3.43, 33.64, 0.85, 20.7, 5.69, 4.9),
    2: (27.84, 4.75, 7.92, 19.5, 3.3, 5.62, 13.94),
    3: (58.49, 5.72, 3.79, 26.21, 1.55, 19.24, 7.79),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (0.0882654, -3.72261e-04, -6.26683e-06, 7.60386e-07, -1.17611e-08),
    14: (-15.4914, 1.11231e-04, 9.16897e-06, 4.07239e-07, 2.20754e-08),
}  # fmt: skip


def rows(d5, d11, d18, d21):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (40.508, 1.1, (1.84666, 23.9)),  # 1
        (26.505, 2.85, (1.497, 81.5)),
        (117.405, 0.2, None),
        (28.036, 2.3, (1.6968, 55.5)),
        (115.344, d5, None),  # 5
        (496.06, 0.8, (1.83481, 42.7)),
        (6.978, 3.11, None),
        (-19.492, 0.65, (1.6968, 55.5)),
        (27.002, 0.95, None),
        (17.132, 1.3, (1.94595, 18)),  # 10
        (86.758, d11, None),
        (INF, 1.1, None),  # 12: stop
        (6.129, 2.6, (1.55332, 71.7)),
        (-19.64, 1.44, None),
        (30.262, 0.7, (1.8061, 33.3)),  # 15
        (5.458, 0.36, None),
        (7.69, 2.2, (1.48749, 70.2)),
        (43.575, d18, None),
        (16.72, 2.5, (1.65844, 50.9)),
        (-30.217, 0.8, (1.84666, 23.9)),  # 20
        (-745.365, d21, None),
        (INF, 0.8, (1.51633, 64.1)),
        (INF, 0.23, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8314996B2/embodiment-2")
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
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    # From surface 21, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[20:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
