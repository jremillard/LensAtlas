"""Zoom lens, 6 elements, 6.421 to 18.471 mm, f/3.3 to 5.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.32  # no value depends on it

POSITIONS = {  # d4, d9, d11
    1: (10.803, 5.397, 1.987),
    2: (4.592, 4.411, 6.555),
    3: (0.55, 5.324, 10.921),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -0.00069963, -3.8289e-05, 1.6845e-06, -9.9045e-08),
    6: (0.0, -0.00018911, 2.5782e-05, -2.604e-07, 0.0),
    9: (0.0, 0.0037473, 0.00039515, -5.7133e-05, 1.3231e-05),
    10: (-8.6949, -0.0002346, 7.2885e-05, -1.8393e-05, 1.7472e-06),
}  # fmt: skip


def rows(d4, d9, d11):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (-32.124, 1.0, 1.8061),  # 1
        (5.093, 1.276, None),
        (9.074, 1.9, 1.80518),
        (101.12, d4, None),
        (INF, 0.0, None),  # 5
        (4.169, 2.3, 1.58913),
        (-8.891, 0.7, 1.90366),
        (25.399, 2.4, 1.497),
        (-20.234, d9, None),
        (-20.714, 1.0, 1.6935),  # 10
        (-128.281, d11, None),
        (INF, 0.86, 1.53996),
        (INF, 0.27, None),
        (INF, 0.5, 1.51633),
        (INF, 0.69, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7212351B2/table-22")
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
