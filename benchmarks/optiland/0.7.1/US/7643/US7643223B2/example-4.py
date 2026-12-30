"""Folded zoom lens for flat cameras, 5.07 to 19.5 mm, example 4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.25  # no value depends on it

POSITIONS = {  # d6, d11, d14, d19
    1: (0.6, 7.66, 10.45, 2.9),
    2: (4.29, 3.98, 6.34, 6.99),
    3: (7.78, 0.5, 1.05, 12.27),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -4.7072e-06, -4.77883e-06, 2.63447e-07, -5.49536e-09),
    6: (0.0, 9.65912e-05, -2.86497e-06, 1.77246e-07, -4.17301e-09),
    12: (0.0, 0.0013632, 4.54543e-06, 9.34431e-06, 0.0),
    13: (0.0, 0.00203644, -5.56638e-06, 1.59247e-05, 0.0),
    15: (0.0, -0.000288102, -3.59977e-05, 2.96404e-06, -1.34151e-07),
    16: (0.0, -7.82012e-05, -3.28073e-05, 2.55029e-06, -1.13782e-07),
    20: (0.0, -4.0715e-05, 3.37619e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d11, d14, d19):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (INF, 0.8, 2.00069),  # 1
        (11.678, 2.17, None),
        (INF, 8.4, 1.90366),
        (INF, 0.16, None),
        (16.037, 2.64, 1.76802),  # 5
        (-15.692, d6, None),
        (-57.513, 0.7, 1.883),
        (11.157, 1.05, None),
        (-21.049, 1.62, 1.92286),
        (-6.983, 0.7, 1.883),  # 10
        (237.248, d11, None),
        (6.832, 1.23, 1.55087),
        (18.866, 0.63, None),
        (INF, d14, None),
        (8.327, 2.44, 1.55087),  # 15
        (-28.146, 0.15, None),
        (8.647, 2.66, 1.883),
        (-39.717, 0.74, 2.00069),
        (4.56, d19, None),
        (10.171, 2.94, 1.497),  # 20
        (-121.543, 2.49, None),
        (INF, 0.5, 1.54771),
        (INF, 0.5, None),
        (INF, 0.5, 1.51633),
        (INF, 0.37, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7643223B2/example-4")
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
