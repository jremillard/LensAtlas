"""Zoom lens, 15 elements, 29 to 100.96 mm, f/3.12 to 8.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d11, d14, d21, d27
    1: (8.5, 1.8, 4.8, 11.84, 6.779524),
    2: (4.97, 5.6, 2.91, 4.63, 26.895862),
    3: (1.04, 7.89, 0.78, 1.2, 60.456685),
}

ASPHERES = {  # surface: K, A4, A6
    21: (-5.761, 1.538e-05, 8.104e-08),
}  # fmt: skip


def rows(d6, d11, d14, d21, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (-297.03, 1.3, 1.77259),  # 1
        (29.39, 1.13, None),
        (47.46, 1.2, 1.69679),
        (25.11, 0.3, None),
        (25.73, 2.5, 1.80518),  # 5
        (53.07, d6, None),
        (26.63, 1.0, 1.84665),
        (15.07, 2.9, 1.48749),
        (128.19, 0.2, None),
        (17.88, 2.6, 1.60311),  # 10
        (-148.99, d11, None),
        (-25.44, 1.0, 1.71999),
        (23.54, 2.5, 1.68893),
        (-100.91, d14, None),
        (INF, 1.1, None),  # 15
        (-66.17, 0.8, 1.48749),
        (20.3, 2.68, 1.78589),
        (-24.52, 0.21, None),
        (206.69, 4.16, 1.48749),
        (-13.39, 1.1, 1.80518),  # 20
        (-44.24, d21, None),
        (-68.32, 2.56, 1.84665),
        (-26.63, 0.2, None),
        (-29.94, 1.3, 1.804),
        (-281.2, 3.2, None),  # 25
        (-22.29, 1.5, 1.77249),
        (2631.38, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5691851A/example-41")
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
