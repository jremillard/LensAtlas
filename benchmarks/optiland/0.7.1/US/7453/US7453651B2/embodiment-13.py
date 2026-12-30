"""Zoom lens, 6 elements, 6.42 to 18.28 mm, f/2.85 to 5.14. Optiland 0.7.1.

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

POSITIONS = {  # d4, d10, d16
    1: (16.04, 9.33, 0.481713),
    2: (7.1, 13.41, 0.500591),
    3: (1.85, 20.27, 0.489293),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 0.000889468, -6.12117e-05, 2.31844e-06, -4.45043e-08, 3.31752e-10),
    2: (0.0, 0.000403454, -3.73667e-05, -3.07454e-06, 2.41761e-07, -6.0402e-09),
    5: (0.0, -0.00045625, 2.99762e-06, -6.77079e-07, 6.20121e-08, 0.0),
    6: (0.0, 0.000723928, -1.04112e-05, 1.26609e-06, -1.36888e-08, 0.0),
}  # fmt: skip


def rows(d4, d10, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (159.208, 0.73, 1.85049),  # 1
        (5.404, 2.33, None),
        (9.711, 1.43, 1.92286),
        (18.445, d4, None),
        (5.806, 1.94, 1.58313),  # 5
        (-15.871, 1.45, None),
        (-53.573, 0.6, 2.0816),
        (6.738, 1.2, None),
        (12.846, 1.57, 1.51823),
        (-6.398, d10, None),  # 10
        (-6.102, 0.85, 1.80518),
        (-7.64, 1.5, None),
        (INF, 0.64, 1.54892),
        (INF, 0.64, None),
        (INF, 0.64, 1.5168),  # 15
        (INF, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7453651B2/embodiment-13")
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
