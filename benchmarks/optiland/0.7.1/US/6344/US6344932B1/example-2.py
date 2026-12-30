"""Zoom lens, 11 elements, 1 to 9.66 mm, f/1.66 to 2.83. Optiland 0.7.1.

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

POSITIONS = {  # d5, d10, d15, d18, d20
    1: (0.14, 2.21, 1.26, 0.61, 0.7300736),
    2: (1.66, 0.69, 0.55, 1.32, 0.7115986),
    3: (1.95, 0.4, 1.42, 0.45, 0.6810474),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (-3.56929, -0.469396, 0.0628488, 1.96746, -6.80955, 6.69503),
    12: (-2.59294, 0.0542937, -0.00112239, -0.00831288, 0.00254413, 0.0),
    13: (-1.15618, 0.0230523, 0.0102294, -0.0151692, 0.00502812, 0.0),
    16: (-15.5419, 0.0699685, -0.0321991, -0.0839273, 0.168744, -0.098475),
}  # fmt: skip


def rows(d5, d10, d15, d18, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (5.353, 0.19, 1.84666),  # 1
        (2.992, 1.14, 1.696797),
        (-62.217, 0.05, None),
        (2.724, 0.63, 1.696797),
        (6.005, d5, None),  # 5
        (5.14, 0.14, 1.882997),
        (0.818, 0.39, None),
        (-0.897, 0.26, 1.696797),
        (5.336, 0.42, 1.84666),
        (-4.493, d10, None),  # 10
        (INF, 0.22, None),
        (1.425, 0.86, 1.58313),
        (-3.809, 0.04, None),
        (2.097, 0.15, 1.84666),
        (1.293, d15, None),  # 15
        (2.856, 0.61, 1.58313),
        (-1.944, 0.14, 1.84666),
        (-3.474, d18, None),
        (INF, 0.82, 1.51633),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6344932B1/example-2")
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
