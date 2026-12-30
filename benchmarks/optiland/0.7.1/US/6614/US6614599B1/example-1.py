"""Zoom lens, 9 elements, 4.386 to 12.642 mm, f/2.36 to 3.99. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.22  # no value depends on it

POSITIONS = {  # d7, d15
    1: (17.15, 1.0),
    2: (6.98, 5.01),
    3: (1.0, 11.77),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -0.000437407, 2.95376e-10, -1.05245e-07, -2.15246e-09),
    9: (0.0, -0.000205174, -6.60605e-06, 8.45958e-07, -3.81345e-08),
    16: (0.0, -0.000557767, 1.64691e-05, -8.27513e-07, 1.69001e-08),
}  # fmt: skip


def rows(d7, d15):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (30.608, 1.1, 1.6968),  # 1
        (9.922, 2.42, None),
        (27.009, 0.95, 1.7859),
        (8.504, 0.1, 1.52555),
        (6.982, 2.73, None),  # 5
        (12.311, 2.23, 1.80518),
        (32.087, d7, None),
        (INF, 0.94, None),
        (30.723, 1.6, 1.60311),
        (-12.949, 0.5, None),  # 10
        (5.242, 3.55, 1.61272),
        (-89.064, 0.5, 1.74077),
        (3.847, 2.19, None),
        (-20.881, 1.37, 1.51633),
        (-9.365, d15, None),  # 15
        (39.137, 2.46, 1.56384),
        (-9.532, 4.2, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6614599B1/example-1")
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
