"""Zoom lens, 12 elements, 1 to 9.65 mm, f/1.7 to 2.4. Optiland 0.7.1.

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

POSITIONS = {  # d5, d11, d18, d26
    1: (0.11, 3.69, 1.37, 0.5112494),
    2: (1.74, 2.06, 0.88, 0.9994516),
    3: (3.36, 0.44, 1.46, 0.4268496),
}

ASPHERES = {  # surface: K, A4, A6, A8
    13: (0.0, 0.000847178, -0.000829921, 0.000618231),
}  # fmt: skip


def rows(d5, d11, d18, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (8.8952, 0.1625, 1.80518),  # 1
        (4.1225, 0.9375, 1.60311),
        (-17.6887, 0.025, None),
        (3.2344, 0.5, 1.63854),
        (5.9277, d5, None),  # 5
        (4.5269, 0.1125, 1.6968),
        (1.1374, 0.6, None),
        (-1.7644, 0.1, 1.51633),
        (1.5933, 0.15, None),
        (1.8639, 0.3125, 1.84666),  # 10
        (4.8884, d11, None),
        (INF, 0.2575, None),
        (8.5679, 0.5625, 1.58313),
        (-2.9851, 0.125, None),
        (-2.2031, 0.125, 1.80518),  # 15
        (-3.2368, 0.0187, None),
        (2.862, 0.35, 1.51602),
        (6.9078, d18, None),
        (4.6284, 0.1125, 1.84666),
        (2.1355, 0.1, None),  # 20
        (2.7094, 0.4375, 1.51633),
        (-6.7489, 0.0187, None),
        (2.9599, 0.375, 1.48749),
        (-17.0381, 1.375, None),
        (INF, 0.75, 1.51633),  # 25
        (INF, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5638216A/example-3")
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
