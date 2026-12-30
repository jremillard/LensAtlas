"""Zoom lens, 11 elements, 1 to 9.77 mm, f/1.85 to 2.57. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d17, d22
    1: (0.13, 2.51, 1.42, 0.277912),
    2: (1.94, 0.7, 0.6, 1.083938),
    3: (2.45, 0.19, 1.48, 0.208826),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (-2.933, 0.0701, -0.01269, -0.00476, 0.003375),
    17: (-49.36, 0.0749, -0.03698, 0.007116, 0.0),
    18: (-4.241, 0.03389, -0.009367, 0.01652, -0.005909),
}  # fmt: skip


def rows(d5, d10, d17, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (12.041, 0.17, 1.80518),  # 1
        (3.662, 1.19, 1.69679),
        (-15.896, 0.04, None),
        (2.995, 0.59, 1.77249),
        (6.384, d5, None),  # 5
        (4.213, 0.14, 1.88299),
        (0.999, 0.52, None),
        (-1.184, 0.12, 1.69679),
        (1.425, 0.42, 1.84666),
        (-14.838, d10, None),  # 10
        (INF, 0.33, None),
        (1.485, 0.7, 1.6691),
        (-15.967, 0.03, None),
        (2.006, 0.14, 1.84666),
        (1.169, 0.24, None),  # 15
        (2.449, 0.35, 1.58312),
        (4.14, d17, None),
        (2.346, 0.63, 1.58913),
        (-1.584, 0.12, 1.84666),
        (-3.394, 0.7, None),  # 20
        (INF, 0.86, 1.51633),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6606194B2/example-2")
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
