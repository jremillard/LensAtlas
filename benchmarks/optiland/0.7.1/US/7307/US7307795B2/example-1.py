"""Zoom lens, 6 elements, 5.95 to 17.06 mm, f/2.84 to 5.05. Optiland 0.7.1.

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

POSITIONS = {  # d4, d10, d12, d14
    1: (11.7, 4.57, 2.5, 1.004192),
    2: (2.04, 13.54, 1.19, 1.021164),
    3: (0.91, 15.74, 1.15, 1.031712),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.00016168, -2.27651e-06, 2.40573e-08),
    2: (-1.59793, 0.00158635, 9.56045e-07, 2.10463e-07),
    6: (-0.287748, -7.69444e-05, -1.29351e-06, 0.0),
}  # fmt: skip


def rows(d4, d10, d12, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (27.62, 1.2, 1.882997),  # 1
        (4.71, 1.3, None),
        (6.882, 1.95, 1.84666),
        (15.357, d4, None),
        (INF, -0.5, None),  # 5
        (4.031, 1.7, 1.882997),
        (14.306, 0.6, 1.808095),
        (3.293, 0.63, None),
        (12.095, 1.3, 1.696797),
        (-16.863, d10, None),  # 10
        (20.17, 1.3, 1.696797),
        (-73.163, d12, None),
        (INF, 1.9, 1.51633),
        (INF, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7307795B2/example-1")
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
