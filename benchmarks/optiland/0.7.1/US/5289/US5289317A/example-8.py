"""Zoom lens, 8 elements, 36 to 102 mm, f/3.5 to 8.24. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d13, d17
    1: (15.12, 14.4, 10.58003),
    2: (8.06, 4.03, 41.62756),
    3: (1.0, 2.5, 63.8482),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (0.0, -1.19e-05, -5.05e-09, -5.95e-10, -1.31e-12),
}  # fmt: skip


def rows(d4, d13, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (-55.52, 1.5, 1.71299),  # 1
        (20.98, 1.35, None),
        (23.04, 4.2, 1.64769),
        (778813.68, d4, None),
        (33.41, 2.42, 1.51633),  # 5
        (-119.99, 0.15, None),
        (17.1, 4.35, 1.56384),
        (-199.64, 0.25, None),
        (-65.04, 5.05, 1.80518),
        (16.03, 0.55, None),  # 10
        (28.18, 3.77, 1.64769),
        (-34.44, 1.0, None),
        (INF, d13, None),
        (-86.76, 3.39, 1.585),
        (-19.83, 3.06, None),  # 15
        (-13.97, 1.5, 1.71299),
        (1037.24, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5289317A/example-8")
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
