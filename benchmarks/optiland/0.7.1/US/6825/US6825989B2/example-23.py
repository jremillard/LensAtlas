"""Zoom lens, 16 elements, 7.26 to 74.744 mm, f/2.8 to 3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16
EPD = 0.36  # no value depends on it

POSITIONS = {  # d6, d13, d16, d21, d24, d29
    1: (1.59627, 44.75692, 17.39564, 1.58062, 9.55837, 4.66609),
    2: (31.97645, 12.18599, 8.62546, 11.29335, 6.833, 6.44892),
    3: (59.2244, 2.03777, 1.04694, 21.65579, 4.68713, 5.81086),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, 1.8629e-05, 6.9168e-08, -2.7327e-10, 1.2121e-12),
    17: (0.0, -1.6089e-05, -2.0073e-08, 3.8142e-10, -2.1082e-12),
    25: (0.0, -1.5463e-05, -2.6231e-08, 2.4043e-10, -9.6547e-13),
}  # fmt: skip


def rows(d6, d13, d16, d21, d24, d29):
    """Surfaces 1 to 35: radius, thickness, index."""
    return [
        (120.4727, 2.6, 1.84666),  # 1
        (73.3708, 0.2, None),
        (76.1454, 6.537, 1.497),
        (2489.4366, 0.2, None),
        (67.2263, 5.171, 1.6968),  # 5
        (274.6988, d6, None),
        (714.7087, 1.7, 1.7725),
        (16.1327, 8.777, None),
        (-81.5087, 1.5, 1.6935),
        (-1305.7058, 4.0368, None),  # 10
        (-20.2734, 1.179, 1.48749),
        (-62.9405, 4.8993, 1.84666),
        (-30.8273, d13, None),
        (-15.4268, 1.3, 1.7725),
        (-18.4448, 1.1025, None),  # 15
        (INF, d16, None),
        (25.1535, 5.5136, 1.497),
        (-55.2846, 1.5487, None),
        (64.5304, 1.101, 1.8061),
        (18.9507, 5.1163, 1.497),  # 20
        (-43.1776, d21, None),
        (-77.9341, 0.9, 1.51633),
        (13.4277, 3.485, 1.84666),
        (17.9962, d24, None),
        (21.5792, 4.5936, 1.497),  # 25
        (-34.1855, 0.15, None),
        (300.7621, 4.4791, 1.618),
        (-17.4341, 1.0, 1.84666),
        (-75.6852, d29, None),
        (INF, 16.0, 1.51633),  # 30
        (INF, 1.0, None),
        (INF, 2.6, 1.54771),
        (INF, 1.0, None),
        (INF, 0.75, 1.51633),
        (INF, 1.24, None),  # 35
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6825989B2/example-23")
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
