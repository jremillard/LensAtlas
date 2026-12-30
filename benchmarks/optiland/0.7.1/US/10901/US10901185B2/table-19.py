"""Miniature camera lens, 6 elements, 1.18 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.059  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    3: (-81.6476, -0.15441, 0.28496, -2.722, 15.158, -52.058, 112.27, -147.21, 107.2, -33.189),
    4: (-1.0055, -0.31313, -1.1324, 45.353, -592.06, 4581.9, -21927.0, 63593.0, -102410.0, 70311.0),
    6: (-2.0988, -0.30194, 0.97125, -4.5104, 30.534, -168.42, 614.67, -1364.8, 1672.6, -851.42),
    7: (-1.5588, 1.0562, -20.817, 195.71, -1161.5, 4597.7, -12127.0, 20489.0, -20071.0, 8695.3),
    8: (4.5562, 0.83253, -20.31, 185.64, -1026.5, 3758.3, -9187.9, 14446.0, -13225.0, 5375.1),
    9: (-3.161, -0.39452, 0.21001, 4.7414, -8.9018, -53.153, 301.77, -654.69, 684.27, -285.18),
    10: (-8.0801, -0.67929, 4.4959, -27.563, 136.01, -461.28, 1032.2, -1442.7, 1133.4, -381.22),
    11: (31.9201, -0.76844, 2.2218, -3.5255, -5.0936, 52.811, -150.93, 224.53, -171.96, 53.06),
    12: (-5.1927, -0.24723, -0.53968, 1.9358, -2.6476, 1.5893, 0.38603, -1.3256, 0.85576, -0.19836),
    13: (-1.0646, -0.59527, 0.078865, 1.3707, -3.2811, 4.2361, -3.4033, 1.6824, -0.46663, 0.055295),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (8.5914, 0.45, 1.59),  # 1
    (0.9008, 0.7104, None),
    (-8.6156, 1.0, 1.67),
    (-4.1145, 0.0513, None),
    (INF, 0.115, None),  # 5
    (1.2006, 0.5829, 1.55),
    (-0.9736, 0.03, None),
    (-2.3089, 0.22, 1.65),
    (1.1434, 0.0843, None),
    (1.7557, 0.5047, 1.55),  # 10
    (-5.0624, 0.4021, None),
    (0.9254, 0.3403, 1.54),
    (0.8792, 0.5553, None),
    (INF, 0.11, 1.52),
    (INF, 0.2851, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10901185B2/table-19")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
