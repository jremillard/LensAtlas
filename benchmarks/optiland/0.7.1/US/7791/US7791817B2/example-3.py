"""Zoom lens, 9 elements, 5.07 to 17.38 mm, f/3.30 to 5.10. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.25  # no value depends on it

POSITIONS = {  # d7, d15, d17
    1: (16.63, 3.24, 3.92),
    2: (8.99, 2.93, 11.88),
    3: (1.98, 16.3, 5.53),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, -0.000180433, -6.62233e-07, -4.72215e-07, 1.8681e-08, -3.99354e-10),
    9: (0.0, -0.000248988, -9.02312e-06, 4.37993e-07, -2.13163e-08, 0.0),
    10: (0.0, 5.94815e-05, -5.56616e-06, 2.19551e-07, -1.34713e-08, 0.0),
    18: (0.0, -0.00111958, 8.51909e-05, -2.98901e-06, 2.01912e-08, 0.0),
    19: (0.0, -0.00272379, 0.000373308, -2.00079e-05, 4.70692e-07, -4.35154e-09),
}  # fmt: skip


def rows(d7, d15, d17):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (37.875, 1.0, 1.85135),  # 1
        (6.325, 3.1, None),
        (INF, 7.8, 1.83481),
        (INF, 0.2, None),
        (1354.124, 0.66, 1.497),  # 5
        (10.228, 1.72, 1.90366),
        (29.207, d7, None),
        (INF, 0.75, None),
        (11.431, 3.25, 1.59201),
        (-14.592, 0.1, None),  # 10
        (7.477, 2.0, 1.741),
        (-49.707, 0.1, None),
        (-173.749, 1.51, 1.883),
        (-9.286, 0.66, 1.90366),
        (4.418, d15, None),  # 15
        (49.887, 0.7, 1.804),
        (16.178, d17, None),
        (10.157, 3.57, 1.58913),
        (-12.911, 0.5, None),
        (INF, 0.5, 1.54771),  # 20
        (INF, 0.5, None),
        (INF, 0.5, 1.51633),
        (INF, 0.37, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7791817B2/example-3")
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
