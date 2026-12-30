"""Zoom lens, 9 elements, 2.973 to 8.568 mm, f/2.42 to 4.09. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.15  # no value depends on it

POSITIONS = {  # d7, d15
    1: (12.07, 0.68),
    2: (4.9, 3.82),
    3: (0.68, 9.11),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -0.0016276, 1.46118e-09, -2.79032e-06, -7.03666e-09),
    9: (0.0, -0.000386799, -2.9526e-05, 7.94144e-06, -5.69253e-07),
}  # fmt: skip


def rows(d7, d15):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (14.013, 0.75, 1.6968),  # 1
        (5.805, 2.36, None),
        (25.313, 0.64, 1.816),
        (6.158, 0.07, 1.52555),
        (4.813, 2.1, None),  # 5
        (10.175, 1.49, 1.80518),
        (52.93, d7, None),
        (INF, 0.65, None),
        (130.178, 1.0, 1.60311),
        (-8.73, 0.34, None),  # 10
        (4.132, 3.55, 1.61272),
        (-6.617, 0.34, 1.74077),
        (3.048, 1.46, None),
        (-39.71, 0.99, 1.60342),
        (-7.754, d15, None),  # 15
        (9.702, 1.86, 1.56384),
        (-12.781, 2.85, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6614599B1/example-7")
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
