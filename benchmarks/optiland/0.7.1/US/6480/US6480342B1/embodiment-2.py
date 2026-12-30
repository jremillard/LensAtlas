"""Zoom lens, 8 elements, 39.299 to 110.993 mm, f/4.76 to 10.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d15
    1: (13.14, 9.28341),
    2: (5.66, 36.20429),
    3: (2.11, 72.30549),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (2.015, -0.000111124, -8.20145e-07, 4.07899e-09, -2.21819e-10, 2.41621e-12),
    9: (309.033, 6.65118e-05, 1.75447e-07, 1.25145e-08, -1.87071e-10, 1.25257e-12),
}  # fmt: skip


def rows(d8, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (700.0, 1.26, 1.7),  # 1
        (46.971, 0.5, None),
        (27.843, 2.0, 1.52542),
        (29.081, 3.18, None),
        (55.992, 2.02, 1.62004),  # 5
        (14.459, 7.37, 1.56384),
        (-14.459, 1.0, None),
        (INF, d8, None),
        (-161.432, 0.24, 1.5254),
        (-497.273, 1.39, 1.60738),  # 10
        (27.997, 0.25, None),
        (25.914, 3.77, 1.54814),
        (-53.395, 4.64, None),
        (-10.842, 1.53, 1.6968),
        (-46.155, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6480342B1/embodiment-2")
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
