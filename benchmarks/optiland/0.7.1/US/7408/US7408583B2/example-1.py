"""Zoom lens, 10 elements, 5 to 15 mm, f/2.8 to 4.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.25  # no value depends on it

POSITIONS = {  # d4, d8, d11, d18, d24
    1: (3.233, 13.31, 2.856, 2.371, 1.190144),
    2: (1.674, 4.79, 8.402, 6.904, 1.191189),
    3: (1.2, 0.7, 5.98, 13.89, 1.194185),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, 0.00029414098, -2.4733506e-05, 8.7070898e-07, -1.2827015e-08),
    6: (0.0, 0.00020824187, -2.2777976e-05, 8.3844415e-07, -1.2745727e-08),
    18: (0.0, 0.00062307152, 4.2691528e-05, -3.8772774e-06, 0.0),
    19: (0.0, -0.00036121443, 3.7845288e-05, -5.4090483e-06, 3.8670552e-08),
    20: (0.0, 0.0014658788, -7.7179378e-06, -1.4042061e-06, 0.0),
}  # fmt: skip


def rows(d4, d8, d11, d18, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (31.701, 0.9, 1.85),  # 1
        (8.647, 2.088, None),
        (INF, 8.5, 1.84666),
        (INF, d4, None),
        (-21.782, 1.1, 1.522),  # 5
        (11.586, 0.9, None),
        (14.073, 1.524, 1.80518),
        (358422.94, d8, None),
        (43.083, 2.062, 1.63854),
        (-9.18, 0.8, 1.84666),  # 10
        (-16.737, d11, None),
        (INF, 0.722, None),
        (7.459, 1.978, 1.62041),
        (33.058, 1.044, None),
        (11.623, 3.032, 1.75),  # 15
        (-5.814, 0.01, 1.514),
        (-5.814, 1.357, 1.84506),
        (5.068, d18, None),
        (-18.602, 2.356, 1.522),
        (-5.401, 0.6, None),  # 20
        (INF, 1.667, 1.5168),
        (INF, 0.556, None),
        (INF, 0.833, 1.5168),
        (INF, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7408583B2/example-1")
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
