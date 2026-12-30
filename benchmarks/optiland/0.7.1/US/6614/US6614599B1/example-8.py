"""Zoom lens, 8 elements, 3.293 to 9.524 mm, f/2.31 to 4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.16  # no value depends on it

POSITIONS = {  # d6, d14
    1: (12.14, 0.75),
    2: (4.96, 4.32),
    3: (0.75, 10.31),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -0.000428951, -1.40724e-06, 9.12064e-13, -1.28146e-10),
    8: (0.0, -0.000235699, -4.89159e-06, 1.5442e-06, -1.27205e-07),
    15: (0.0, -0.000939428, 5.60401e-05, -4.51224e-06, 1.2859e-07),
}  # fmt: skip


def rows(d6, d14):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (55.12, 0.83, 1.6968),  # 1
        (10.332, 3.0, None),
        (-965.135, 0.72, 1.816),
        (6.176, 2.35, None),
        (11.134, 1.54, 1.80518),  # 5
        (66.559, d6, None),
        (INF, 0.31, None),
        (17.836, 1.25, 1.60311),
        (-12.214, 0.38, None),
        (4.809, 3.48, 1.61272),  # 10
        (-10.031, 0.38, 1.72825),
        (3.365, 2.07, None),
        (35.376, 1.24, 1.51633),
        (-13.694, d14, None),
        (14.404, 1.73, 1.56384),  # 15
        (-11.239, 3.16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6614599B1/example-8")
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
