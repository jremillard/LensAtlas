"""Zoom lens, 7 elements, 5.97 to 16.88 mm, f/2.87 to 5.22. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.3  # no value depends on it

POSITIONS = {  # d6, d12, d16
    1: (13.451, 5.078, 2.145023),
    2: (6.223, 9.655, 2.14472),
    3: (1.853, 17.474, 2.143411),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (-1.9643, -4.4432e-05, -1.037e-05, 1.3375e-06, -8.9536e-08),
    13: (15.8196, -0.00045173, 2.2717e-05, -1.5258e-06, 3.3056e-08),
}  # fmt: skip


def rows(d6, d12, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (19.1828, 1.1, 1.834),  # 1
        (7.3466, 1.75, None),
        (-143.678, 1.0, 1.804),
        (10.5443, 0.8, None),
        (10.4893, 2.3, 1.80518),  # 5
        (120.8022, d6, None),
        (INF, 0.4, None),
        (9.692, 2.0, 1.58313),
        (-22.1432, 0.1, None),
        (7.4756, 2.55, 1.804),  # 10
        (-9.4517, 0.9, 1.69895),
        (3.8988, d12, None),
        (25.703, 2.5, 1.58313),
        (-13.609, 0.6, None),
        (INF, 2.17, 1.51633),  # 15
        (INF, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6833964B2/example-1")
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
