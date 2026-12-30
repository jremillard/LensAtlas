"""Zoom lens, 7 elements, 6.6 to 31.76 mm, f/4.47 to 5.99. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.33  # no value depends on it

POSITIONS = {  # d4, d8, d13, d15
    1: (1.18, 12.07, 4.74, 3.31),
    2: (7.61, 5.03, 8.3, 4.3),
    3: (17.27, 0.55, 9.73, 3.77),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.065, 0.000293685, -1.29521e-05, 2.63539e-07, -7.77717e-10),
    6: (-0.216, -0.000274527, 5.81879e-06, -2.46028e-06, 7.68048e-08),
    10: (-0.052, -0.00129073, -6.12402e-06, 1.86699e-06, 0.0),
    11: (0.0, 0.000799142, 6.5626e-05, 4.48582e-06, 6.32654e-08),
    14: (-0.88, 3.32538e-05, 3.03636e-05, -2.12591e-06, 0.0),
}  # fmt: skip


def rows(d4, d8, d13, d15):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (21.447, 0.8, 1.92286),  # 1
        (16.568, 0.33, None),
        (19.065, 3.0, 1.72916),
        (-635.214, d4, None),
        (-27.371, 1.0, 1.883),  # 5
        (5.547, 1.71, None),
        (10.368, 2.16, 1.92286),
        (32.087, d8, None),
        (INF, 0.1, None),
        (4.015, 2.14, 1.58313),  # 10
        (-20.737, 0.07, None),
        (6.067, 1.07, 1.92286),
        (3.042, d13, None),
        (13.673, 2.68, 1.52542),
        (-65.892, d15, None),  # 15
        (INF, 0.5, 1.54771),
        (INF, 0.5, None),
        (INF, 0.5, 1.51633),
        (INF, 0.5, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8049970B2/example-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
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
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
