"""Zoom lens, 11 elements, 6.5 to 24 mm, f/3.6 to 4.72. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.33  # no value depends on it

POSITIONS = {  # d6, d11, d15, d18, d26
    1: (0.4, 6.902, 7.477, 1.675, 1.993163),
    2: (4.178, 3.124, 4.366, 4.786, 2.012823),
    3: (6.902, 0.4, 1.037, 8.115, 1.980598),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -1.42042e-05, -1.88305e-06, 5.0945e-09, -8.56261e-10),
    6: (0.0, 0.000126966, -3.65682e-06, 8.65671e-08, -2.01355e-09),
    7: (0.0, -0.00300749, 0.000405466, -2.83892e-05, 8.2942e-07),
    8: (0.0, -0.00396463, 0.000467852, -3.45251e-05, 1.06167e-06),
    12: (0.0, -0.000236511, 7.43299e-07, 1.93594e-07, -1.25144e-08),
    16: (0.0, -9.92307e-05, 3.73471e-06, -5.81173e-08, 5.31392e-09),
}  # fmt: skip


def rows(d6, d11, d15, d18, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (23.9825, 0.6, 1.92286),  # 1
        (9.4077, 1.8, None),
        (INF, 7.8, 1.90366),
        (INF, 0.2, None),
        (12.2493, 2.173, 1.6935),  # 5
        (-17.5388, d6, None),
        (-50.0, 0.65, 1.85135),
        (5.9975, 0.826, None),
        (-24.8904, 0.4, 1.7859),
        (7.0507, 1.354, 1.92286),  # 10
        (41.7324, d11, None),
        (12.1611, 1.3, 1.6935),
        (-50.0372, 0.2, None),
        (INF, 1.5, None),
        (INF, d15, None),  # 15
        (14.9686, 2.072, 1.58313),
        (-5.9077, 0.4, 1.90366),
        (-10.1355, d18, None),
        (9.51, 0.4, 1.90366),
        (5.7169, 1.7, None),  # 20
        (7.6231, 1.71, 1.48749),
        (-139.4932, 0.75, None),
        (50.0, 0.4, 1.84666),
        (14.5022, 7.512, None),
        (INF, 0.3, 1.5168),  # 25
        (INF, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8055126B2/embodiment-1")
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
