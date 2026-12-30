"""Zoom lens, 12 elements, 1 to 8 mm, f/1.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d11, d16, d21, d26
    1: (0.19, 3.7, 3.55, 0.74, 0.378069),
    2: (2.26, 1.41, 2.62, 1.89, 0.382269),
    3: (3.63, 0.26, 3.55, 0.74, 0.384813),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (-0.253, -0.0001968, 0.0001898, 0.0001111, -9.399e-05),
    22: (0.1392, -3.106e-05, -0.0003892, 0.0001106, 0.0),
}  # fmt: skip


def rows(d5, d11, d16, d21, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (10.019, 0.277, 1.80518),  # 1
        (4.876, 1.259, 1.60311),
        (-39.08, 0.037, None),
        (4.79, 0.703, 1.6968),
        (15.516, d5, None),  # 5
        (12.553, 0.166, 1.883),
        (1.538, 0.635, None),
        (-2.51, 0.129, 1.6968),
        (2.733, 0.185, None),
        (3.114, 0.37, 1.84666),  # 10
        (-25.032, d11, None),
        (43.47, 0.129, 1.60311),
        (2.717, 0.74, None),
        (INF, 0.277, None),
        (5.891, 0.648, 1.60342),  # 15
        (-5.939, d16, None),
        (10.288, 0.629, 1.51633),
        (-6.932, 0.027, None),
        (7.417, 0.166, 1.80518),
        (2.617, 1.111, 1.48749),  # 20
        (-6.833, d21, None),
        (3.163, 0.37, 1.58313),
        (4.993, 0.74, None),
        (INF, 0.463, 1.51633),
        (INF, 3.703, 1.60342),  # 25
        (INF, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5530592A/example-16")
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
