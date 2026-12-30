"""Miniature camera lens, 7 elements, 1.72 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.085  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (40.0, 0.5545, -0.78082, 0.95036, -0.75516, 0.29072, 0.0, 0.0),
    2: (-4.5095, 1.1402, -0.8485, 4.1031, -10.571, 23.958, 0.0, 0.0),
    3: (3.2234, 0.12887, -0.72546, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-30.3086, -0.70752, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (7.0149, -0.72764, 0.44338, -4.1753, 14.316, -21.322, 1.0, 49.42),
    6: (-14.2559, -0.019291, -1.6734, 5.5518, -9.9272, 7.106, 0.0, 0.0),
    7: (2.6871, -0.13466, -1.5042, 4.3585, 4.6098, -40.476, 66.429, -36.087),
    8: (-91.6946, 0.0053536, 0.3135, -4.7922, 26.35, -62.45, 69.754, -29.999),
    9: (0.0, -0.23887, 0.88636, -1.1965, 0.54994, 0.0, 0.0, 0.0),
    10: (-1.5902, -0.1253, 0.1273, -0.049493, 0.0, 0.0, 0.0, 0.0),
    11: (-2.1711, 1.0835, -2.935, 2.398, 2.1444, -8.7096, 8.8219, -2.959),
    12: (-29.4346, 1.3422, -3.5891, 5.0408, -4.4673, 2.4563, -0.75382, 0.09753),
    13: (-0.8056, -0.71201, -0.51761, 2.1959, -2.6136, 1.5906, -0.49968, 0.063639),
    14: (-1.7387, -0.75333, 0.80812, -0.63929, 0.32632, -0.08994, 0.0098461, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (50.1026, 0.28, 1.78),  # 1
    (2.0229, 0.2604, None),
    (3.846, 0.5531, 1.78),
    (-3.7547, 0.04, None),
    (2.5125, 0.25, 1.67),  # 5
    (1.7972, 0.05, None),
    (2.2569, 0.28, 1.65),
    (5.6723, 0.04, None),
    (3.5078, 0.6278, 1.55),
    (-1.8536, 0.03, None),  # 10
    (-7.695, 0.28, 1.65),
    (12.9776, 0.03, None),
    (0.8253, 0.3905, 1.54),
    (0.68, 0.4458, None),
    (INF, 0.21, 1.52),  # 15
    (INF, 0.3, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12164082B2/embodiment-4")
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
