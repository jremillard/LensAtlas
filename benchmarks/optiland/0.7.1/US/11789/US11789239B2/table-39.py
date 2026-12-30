"""Miniature camera lens, 7 elements, 4.7371 mm, f/1.5686. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.24  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-1.1332, 0.0154, 0.0091, -0.0108, 0.01, -0.0053, 0.0015, -0.0002, -1e-05, 0.0),
    2: (12.901, -0.0771, 0.0315, 0.036, -0.0911, 0.0858, -0.0454, 0.0132, -0.0016, 0.0),
    3: (9.6379, -0.1255, 0.0603, 0.0962, -0.2261, 0.222, -0.1214, 0.036, -0.0045, 0.0),
    4: (-0.8719, -0.061, 0.0524, 0.0027, 0.0041, -0.069, 0.0931, -0.0498, 0.0101, 0.0),
    5: (0.0, -0.0121, 0.0151, -0.088, 0.1573, -0.1697, 0.1016, -0.0315, 0.004, 0.0),
    6: (-99.0, -0.0237, -0.0073, 0.0365, -0.1182, 0.1732, -0.1421, 0.0603, -0.0104, 0.0),
    7: (0.0, -0.104, -0.0751, 0.2741, -0.5665, 0.6635, -0.4435, 0.1557, -0.0222, 0.0),
    8: (0.0, -0.1088, 0.0332, -0.0258, -0.0057, 0.0249, -0.0175, 0.0048, -0.0003, 0.0),
    9: (0.0, -0.1824, 0.192, -0.1693, 0.1022, -0.0423, 0.0117, -0.002, 0.0002, 0.0),
    10: (-96.971, -0.1318, 0.0661, -0.0223, -0.0048, 0.0087, -0.0034, 0.0006, -4e-05, 0.0),
    11: (-34.065, -0.0075, -0.0001, -0.0106, 0.0081, -0.0035, 0.0008, -0.0001, 4e-06, 0.0),
    12: (-2.7443, 0.1131, -0.0726, 0.0291, -0.0078, 0.0012, -9e-05, 1e-06, 1e-07, 0.0),
    13: (-10.221, -0.0393, -0.0198, 0.0148, -0.0036, 0.0005, -3e-05, 1e-06, -2e-08, 0.0),
    14: (-1.2844, -0.0938, 0.0319, -0.0092, 0.002, -0.0003, 4e-05, -3e-06, 1e-07, -3e-09),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.0122, 1.0601, 1.546),  # 1
    (5.8868, 0.0711, None),
    (5.4922, 0.2, 1.677),
    (3.7029, 0.2969, None),
    (9.976, 0.3703, 1.546),  # 5
    (29.432, 0.1826, None),
    (8.6841, 0.2108, 1.667),
    (6.0112, 0.2603, None),
    (5.7445, 0.2195, 1.619),
    (5.0434, 0.3482, None),  # 10
    (4.8476, 0.9335, 1.546),
    (-1.7967, 0.3268, None),
    (-1.9512, 0.3, 1.546),
    (2.8062, 0.17, None),
    (INF, 0.21, 1.518),  # 15
    (INF, 0.6441, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11789239B2/table-39")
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
