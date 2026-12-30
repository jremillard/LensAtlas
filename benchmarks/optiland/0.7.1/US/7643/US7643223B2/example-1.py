"""Folded zoom lens for flat cameras, 5.08 to 17.75 mm, example 1. Optiland 0.7.1.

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

POSITIONS = {  # d6, d11, d14, d19, d21
    1: (0.6, 7.56, 8.91, 2.78, 3.16),
    2: (4.07, 4.1, 5.11, 6.97, 2.76),
    3: (7.66, 0.5, 1.05, 9.7, 4.09),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -3.35814e-05, -2.66941e-06, 1.24427e-07, -2.70997e-09),
    6: (0.0, 4.27276e-05, -1.53073e-06, 7.81923e-08, -1.96173e-09),
    7: (0.0, 0.000346457, -3.10453e-05, 9.28879e-07, -1.68327e-08),
    8: (0.0, 0.000337536, -2.54529e-05, 2.09249e-07, 0.0),
    12: (0.0, 0.000241522, 2.10041e-05, -9.98821e-07, 0.0),
    13: (0.0, 0.000188466, 4.20577e-05, -2.44231e-06, 0.0),
    15: (0.0, -0.000222549, 4.16143e-05, -2.788e-06, 1.22405e-07),
    16: (0.0, 0.000141387, 3.82748e-05, -2.26325e-06, 1.26788e-07),
}  # fmt: skip


def rows(d6, d11, d14, d19, d21):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (55.879, 0.74, 2.00069),  # 1
        (9.501, 2.64, None),
        (INF, 8.2, 1.90366),
        (INF, 0.2, None),
        (19.185, 2.8, 1.76802),  # 5
        (-14.366, d6, None),
        (-25.592, 0.74, 1.83481),
        (26.661, 0.74, None),
        (-17.188, 1.81, 1.92286),
        (-7.239, 0.7, 1.883),  # 10
        (66.345, d11, None),
        (19.931, 1.01, 1.6779),
        (-61.239, 0.6, None),
        (INF, d14, None),
        (7.455, 2.52, 1.497),  # 15
        (-24.398, 0.15, None),
        (7.284, 3.0, 1.755),
        (-26.33, 0.61, 2.0033),
        (4.475, d19, None),
        (12.017, 2.18, 1.497),  # 20
        (-60.611, d21, None),
        (INF, 0.5, 1.54771),
        (INF, 0.5, None),
        (INF, 0.5, 1.51633),
        (INF, 0.37, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7643223B2/example-1")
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
