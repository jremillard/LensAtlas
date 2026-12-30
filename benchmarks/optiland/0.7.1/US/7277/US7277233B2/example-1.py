"""Zoom lens, 5 elements, 8.203 to 23.275 mm, f/3.17 to 5.21. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.41  # no value depends on it

POSITIONS = {  # d4, d9
    1: (21.11, 9.73),
    2: (9.71, 13.23),
    3: (2.3, 19.7),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-0.294, -7.55134e-05, -5.49709e-07, -4.99503e-08, 1.19213e-12, 0.0),
    6: (-0.845, 0.000313655, 6.27405e-08, 3.18418e-07, -5.48797e-09, 0.0),
    9: (-0.299, 0.00152846, -6.38153e-06, 8.63601e-06, -5.05358e-07, 2.28142e-08),
}  # fmt: skip


def rows(d4, d9):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (108.042, 1.2, 1.76802),  # 1
        (6.708, 2.1, None),
        (10.793, 2.02, 1.90366),
        (23.068, d4, None),
        (INF, -0.85, None),  # 5
        (6.848, 2.71, 1.77377),
        (108.781, 0.8, 1.80518),
        (7.546, 4.11, 1.58313),
        (29.503, d9, None),
        (INF, 0.95, 1.54771),  # 10
        (INF, 0.55, None),
        (INF, 0.5, 1.51633),
        (INF, 1.02, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7277233B2/example-1")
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
