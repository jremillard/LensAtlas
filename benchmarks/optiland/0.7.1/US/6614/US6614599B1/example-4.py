"""Zoom lens, 8 elements, 4.374 to 12.648 mm, f/2.31 to 4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.22  # no value depends on it

POSITIONS = {  # d6, d14
    1: (16.12, 1.0),
    2: (6.58, 5.73),
    3: (1.0, 13.69),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -0.000183153, -3.40705e-07, 1.2521e-13, -9.97522e-12),
    8: (0.0, -0.000100639, -1.1843e-06, 2.11991e-07, -9.90194e-09),
    15: (0.0, -0.000401115, 1.35678e-05, -6.19449e-07, 1.00098e-08),
}  # fmt: skip


def rows(d6, d14):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (73.199, 1.1, 1.6968),  # 1
        (13.721, 3.98, None),
        (-1281.699, 0.95, 1.816),
        (8.202, 3.12, None),
        (14.786, 2.05, 1.80518),  # 5
        (88.39, d6, None),
        (INF, 0.42, None),
        (23.686, 1.66, 1.60311),
        (-16.22, 0.5, None),
        (6.386, 4.62, 1.61272),  # 10
        (-13.321, 0.5, 1.72825),
        (4.469, 2.75, None),
        (46.98, 1.64, 1.51633),
        (-18.186, d14, None),
        (19.128, 2.3, 1.56384),  # 15
        (-14.925, 4.19, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6614599B1/example-4")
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
