"""Projection lens with variable focal length, 7 elements, 1 to 1.1 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.05  # no value depends on it

POSITIONS = {  # d4, d9, d13, d17
    1: (1.004, 0.104, 0.019, 0.0003446922),
    2: (0.902, 0.17, 0.055, -0.0006145963),
    3: (0.839, 0.215, 0.072, -0.001242759),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    1: (-90.99968, -0.117759, 1.68776, -2.34381, 1.08749, 0.243947, 1.05228, -1.24535, 0.813133, -4.87257, 3.71974, 14.7645, -40.8095, 45.049, -18.8998),
    2: (-19.202, -0.0616488, 1.43517, 0.87442, -7.02837, 6.37656, 5.51182, -1.30792, -8.04371, 1.88898, -36.8999, 35.4598, -7.97185, 160.141, -174.774),
    8: (0.0, 0.0, -0.24807, 0.0, -1.13455, 0.0, 2.46754, 0.0, -22.0906, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, 0.0, -0.0829337, 0.0, -0.622022, 0.0, -0.523476, 0.0, -6.77872, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d9, d13, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (2.782, 0.209, 1.491),  # 1
        (1.478, 0.351, None),
        (-4.504, 0.065, 1.4875),
        (0.964, d4, None),
        (2.674, 0.169, 1.804),  # 5
        (-3.282, 0.209, None),
        (INF, 0.962, None),
        (-8.571, 0.261, 1.5686),
        (-1.016, d9, None),
        (-1.142, 0.06, 1.8052),  # 10
        (2.845, 0.312, None),
        (-7.092, 0.265, 1.6031),
        (-1.233, d13, None),
        (2.255, 0.293, 1.6516),
        (-3.887, 0.744, None),  # 15
        (INF, 1.268, 1.5163),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8116010B2/example-14")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
