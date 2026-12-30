"""Zoom lens, 7 elements, 5.15 to 14.935 mm, f/2.87 to 4.87. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.26  # no value depends on it

POSITIONS = {  # d2, d6, d7, d15, d20
    1: (1.5, 8.764, 7.247, 1.2, 2.399869),
    2: (7.067, 3.197, 5.149, 3.297, 2.400257),
    3: (9.064, 1.2, 1.2, 7.247, 2.399293),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, -0.00064387, -1.9207e-05, -1.2155e-06, 1.4868e-07, -1.0117e-08),
    8: (0.0, -0.00020333, -9.2602e-06, 3.9722e-07, 3.7701e-08, -2.8378e-09),
    14: (0.0, 8.9157e-05, -1.3822e-05, 3.4891e-06, -2.3673e-07, 7.6891e-09),
}  # fmt: skip


def rows(d2, d6, d7, d15, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (30.4252, 2.4, 1.48749),  # 1
        (-213.7959, d2, None),
        (-391.6978, 0.8, 1.60311),
        (4.2124, 1.85, None),
        (19.9326, 2.3, 1.80518),  # 5
        (70.4156, d6, None),
        (INF, d7, None),
        (15.2055, 2.4, 1.6779),
        (-27.0786, 0.15, None),
        (7.7585, 2.7, 1.56873),  # 10
        (158.3594, 0.15, None),
        (23.4164, 0.8, 1.84666),
        (5.6921, 1.2, None),
        (41.1812, 2.4, 1.70154),
        (-12.281, d15, None),  # 15
        (INF, 3.2222, 1.51633),
        (INF, 1.7778, 1.617),
        (INF, 1.1111, None),
        (INF, 0.8333, 1.51633),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5808810A/example-1")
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
