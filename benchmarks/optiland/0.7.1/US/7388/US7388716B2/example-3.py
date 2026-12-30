"""Zoom lens, 7 elements, 5.9 to 21.19 mm, f/3.6 to 5.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.3  # no value depends on it

POSITIONS = {  # d4, d10, d14
    1: (14.119, 5.375, 2.556),
    2: (1.31, 11.383, 5.829),
    3: (1.261, 20.289, 0.5),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -0.00032254131, -5.6309851e-05, 3.2891448e-06, -1.5892769e-07),
    6: (0.0, -0.00041674035, -1.5929099e-05, -6.3566809e-07, -2.3607655e-08),
    13: (0.0, -0.00044981911, 5.8942905e-06, -1.3834196e-07, 1.9768636e-09),
}  # fmt: skip


def rows(d4, d10, d14):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (29.104, 0.8, 1.84481),  # 1
        (4.88, 1.575, None),
        (7.343, 1.332, 1.7985),
        (14.627, d4, None),
        (INF, 0.0, None),  # 5
        (4.858, 2.356, 1.85),
        (-19.976, 0.71, 1.74141),
        (3.768, 0.831, None),
        (12.575, 0.906, 1.7937),
        (-36.776, d10, None),  # 10
        (-8.456, 0.7, 1.84805),
        (-21.855, 0.1, None),
        (17.655, 2.337, 1.63546),
        (-8.748, d14, None),
        (INF, 0.5, 1.54426),  # 15
        (INF, 0.5, None),
        (INF, 0.5, 1.5168),
        (INF, 0.8, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7388716B2/example-3")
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
