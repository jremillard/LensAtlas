"""Wide-angle lens, 6 elements, 2.36 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 3
EPD = 0.12  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.0, -0.1308, -0.04626, 0.0, 0.0, 0.0, 0.0, 0.0),
    2: (0.0, -0.1268, 0.04746, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (0.0, -0.008456, 0.1187, -0.3366, 0.3879, 0.0, 0.0, 0.0),
    5: (0.0, -0.02579, 0.006158, -0.3372, 0.295, 0.0, 0.0, 0.0),
    6: (0.0, 0.03409, 0.005121, 0.01884, -0.05584, 0.0, 0.0, 0.0),
    7: (0.0, -0.0342, 0.494, -0.4674, 0.1493, 0.0, 0.0, 0.0),
    8: (0.0, 0.6914, -0.8402, 0.6402, -0.1493, 0.0, 0.0, 0.0),
    9: (0.0, 0.7434, -0.9196, 0.5477, 0.04575, -0.2037, 0.07586, -0.007733),
    10: (0.0, -0.4619, 0.3243, -0.07935, 0.01707, -0.0858, 0.06566, -0.01514),
    11: (0.0, -0.3811, 0.2528, -0.1274, 0.04498, -0.01447, 0.00194, 4.905e-05),
    12: (0.0, 0.3455, -0.3654, 0.1768, -0.02492, -0.01415, 0.006081, -0.0006664),
    13: (0.0, 0.1459, -0.1224, 0.03579, -0.002005, -0.001361, 0.0002959, -1.786e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.408, 0.299, 1.5371),  # 1
    (0.725, 0.654, None),
    (INF, 0.0, None),
    (9.059, 0.61, 1.5371),
    (-1.335, 0.028, None),  # 5
    (2.04, 0.663, 1.5371),
    (-1.931, 0.038, None),
    (-1.282, 0.249, 1.6689),
    (-4.101, 0.744, None),
    (2.682, 0.25, 1.5371),  # 10
    (1.668, 0.116, None),
    (-5.355, 0.345, 1.6689),
    (-100.249, 0.1, None),
    (INF, 0.21, 1.5187),
    (INF, 0.414, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11442248B2/example-7")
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
