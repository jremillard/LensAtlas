"""Miniature camera lens, 6 elements, 4.434 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.27423, 0.004294, 0.0066904, -0.030512, -0.00021677, 0.006924, 0.018958, -0.025598),
    2: (132.46, -0.11657, 0.12021, -0.045125, -0.052342, 0.0084167, 0.018521, -0.010367),
    3: (54.124, -0.139, 0.1952, -0.065034, -0.038705, -0.001238, 0.015688, 6.9566e-05),
    4: (4.8512, -0.057375, 0.10002, -0.030689, 0.0060254, -0.027741, 0.052435, -0.026946),
    5: (0.0, -0.10755, -0.019056, -0.009653, -0.0216, 0.050122, 0.0050871, -0.0068572),
    6: (-5.2949, -0.086978, -0.033074, 0.010432, 0.018193, -0.011399, 0.0046331, 0.0018748),
    7: (-103.45, -0.10933, 0.076269, -0.012337, -0.001555, 0.0013785, -0.0014262, 0.00030767),
    8: (-192.29, -0.11158, 0.060509, -0.0022382, -0.0023317, -0.00031165, 0.00012937, 3.0003e-06),
    9: (-5.0164, -0.064599, 0.0045523, 0.00010292, -0.00096939, 0.00059272, -0.00018914, 2.2639e-05),
    10: (0.0, 0.023688, -0.02971, 0.0091054, -0.0015564, 0.00017183, -1.5412e-05, 7.4571e-07),
    11: (-1.8327, 0.020563, -0.01585, 0.0058112, -0.00099052, 8.9636e-05, -4.2268e-06, 8.3214e-08),
    12: (-4.9266, 0.0071025, -0.0080498, 0.0026522, -0.00051374, 5.2486e-05, -2.6785e-06, 5.8466e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.682, 0.57, 1.5439),  # 1
    (15.248, 0.061, None),
    (8.681, 0.319, 1.6448),
    (3.018, 0.43, None),
    (-23.983, 0.313, 1.741),  # 5
    (-6.62, 0.324, None),
    (-5.49, 0.453, 1.6355),
    (-15.674, 0.362, None),
    (2.835, 0.689, 1.5352),
    (-12.041, 0.624, None),  # 10
    (-1.362, 0.264, 1.741),
    (-5.979, 0.35, None),
    (INF, 0.21, 1.5168),
    (INF, 0.139, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10310217B1/table-9")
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
