"""Zoom lens, 9 elements, 1 to 9.5 mm, f/1.8 to 2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d11, d14, d17, d19
    1: (0.15, 3.15, 1.38, 1.3, 0.2976584),
    2: (1.96, 1.34, 0.74, 1.94, 0.2981603),
    3: (3.02, 0.28, 1.38, 1.3, 0.3044286),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (0.71419, -0.018713, -6.2148e-05, -0.0005906, -0.00052016),
    17: (-2.2656, -0.0011298, -0.0014836, -0.0028468, -0.0007517),
}  # fmt: skip


def rows(d5, d11, d14, d17, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (8.2029, 0.3, 1.84666),  # 1
        (4.4892, 1.48, 1.60311),
        (-43.4681, 0.04, None),
        (3.5123, 0.72, 1.6968),
        (8.668, d5, None),  # 5
        (7.0409, 0.1, 1.883),
        (1.2364, 0.5417, None),
        (-1.9027, 0.1, 1.6968),
        (2.2563, 0.22, None),
        (3.0019, 0.32, 1.84666),  # 10
        (-34.088, d11, None),
        (INF, 0.22, None),
        (3.0542, 0.52, 1.58313),
        (-6.0637, d14, None),
        (2.9936, 0.1, 1.84666),  # 15
        (1.3464, 0.84, 1.58313),
        (-3.2823, d17, None),
        (INF, 1.06, 1.51633),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5638216A/example-19")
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
