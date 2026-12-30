"""Zoom lens, 6 elements, 5.15 to 14.935 mm, f/2.87 to 4.87. Optiland 0.7.1.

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

POSITIONS = {  # d2, d6, d7, d13, d18
    1: (1.5, 9.97, 7.59, 1.2, 3.795688),
    2: (8.065, 3.405, 5.335, 3.455, 3.795999),
    3: (10.27, 1.2, 1.2, 7.59, 3.795605),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, -0.00057015, -2.2168e-05, 2.1662e-06, -2.4455e-07, 5.5662e-09),
    8: (0.0, -0.0006057, -1.0427e-05, -6.0355e-07, 1.1678e-07, -5.0114e-09),
}  # fmt: skip


def rows(d2, d6, d7, d13, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (53.9603, 2.0, 1.48749),  # 1
        (-146.8805, d2, None),
        (-415.1791, 0.8, 1.60311),
        (4.51, 1.8, None),
        (16.8405, 2.1, 1.80518),  # 5
        (55.2922, d6, None),
        (INF, d7, None),
        (5.9721, 3.3, 1.58913),
        (-46.838, 0.15, None),
        (13.2668, 0.8, 1.84666),  # 10
        (5.5478, 1.1, None),
        (22.5379, 2.3, 1.713),
        (-14.4316, d13, None),
        (INF, 3.2222, 1.51633),
        (INF, 1.7778, 1.617),  # 15
        (INF, 1.1111, None),
        (INF, 0.8333, 1.51633),
        (INF, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5808810A/example-5")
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
