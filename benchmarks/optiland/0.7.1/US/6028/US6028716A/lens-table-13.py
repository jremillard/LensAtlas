"""Zoom lens, 12 elements, 28.86 to 101.58 mm, f/3.06 to 9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d10, d16, d22
    1: (9.49, 1.56, 9.64, 6.986666),
    2: (5.78, 5.74, 3.97, 25.136011),
    3: (0.79, 8.67, 0.79, 55.113735),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (6.017, -6.89e-05, -6.114e-07, -4.934e-09),
    16: (-2.445, -0.0001158, 1.246e-07, -1.894e-09),
}  # fmt: skip


def rows(d6, d10, d16, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (101.89, 2.85, 1.51633),  # 1
        (-61.28, 0.84, None),
        (-39.42, 1.2, 1.804),
        (17.9, 1.07, None),
        (19.6, 3.35, 1.84665),  # 5
        (95.82, d6, None),
        (16.21, 0.9, 1.84665),
        (11.92, 4.8, 1.48749),
        (-19.85, 0.9, 1.84665),
        (-27.78, d10, None),  # 10
        (INF, 3.5, None),
        (-26.05, 2.42, 1.80518),
        (-45.55, 0.56, None),
        (-34.59, 1.0, 1.65159),
        (310.25, 5.8, 1.77249),  # 15
        (-13.79, d16, None),
        (-28.83, 2.3, 1.84665),
        (-20.42, 0.24, None),
        (-25.56, 1.3, 1.69679),
        (-131.56, 3.53, None),  # 20
        (-20.55, 1.5, 1.77249),
        (204.29, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6028716A/lens-table-13")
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
