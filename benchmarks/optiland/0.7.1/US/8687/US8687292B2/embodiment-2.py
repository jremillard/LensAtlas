"""Miniature camera lens, 6 elements, 3.58 mm, f/2.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.24152, -0.13645, 0.30178, -0.51267, 0.35517, -0.12227, 0.0, 0.0),
    2: (-7.3574, -0.13058, 0.89077, -1.8635, 1.7971, -0.71153, 0.0, 0.0),
    4: (-4.8121, -0.16634, 0.84419, -1.6205, 1.4741, -0.40218, 0.0, 0.0),
    5: (0.0, -0.11428, -0.076876, 0.23489, -0.2148, -0.13542, 0.47318, 0.0),
    6: (0.0, -0.281, -0.0023605, -0.038961, 0.17937, 0.1982, -0.24117, 0.0),
    7: (3.0, -0.31542, -0.047101, -0.0073475, 0.26066, -0.10989, -0.03313, 0.0),
    8: (-3.7723, -0.33722, 0.097329, 0.48557, -0.68448, 0.54015, -0.17634, 0.0),
    9: (0.25026, -0.29325, 0.31764, 0.0085644, -0.11897, 0.051469, 0.012937, 0.0),
    10: (-8.6057, 0.078826, -0.19025, 0.092275, -0.030406, -0.0009285, 0.0023757, 0.0),
    11: (3.0, 0.17557, -0.38131, 0.30878, -0.17157, 0.060698, -0.011501, 0.00086055),
    12: (-14.098, -0.19002, 0.035324, 0.018523, -0.010336, 0.0022036, -0.00023069, 9.7129e-06),
    13: (-2.6292, -0.18222, 0.097623, -0.042574, 0.012934, -0.0024524, 0.00025592, -1.1161e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.01, 0.186, 1.64),  # 1
    (1.385, 0.225, None),
    (INF, -0.176, None),
    (1.362, 0.484, 1.544),
    (-29.18, 0.386, None),  # 5
    (-6.974, 0.319, 1.544),
    (-6.587, 0.207, None),
    (-1.056, 0.25, 1.64),
    (-2.056, 0.03, None),
    (1.619, 0.33, 1.544),  # 10
    (4.536, 0.328, None),
    (2.204, 1.064, 1.535),
    (1.615, 0.45, None),
    (INF, 0.2, 1.517),
    (INF, 0.48, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8687292B2/embodiment-2")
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
