"""Miniature camera lens, 6 elements, 4.25 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-4.44e-08, -0.0095799, 0.048867, -0.20451, 0.51101, -0.79891, 0.78524, -0.47011, 0.15611, -0.021905),
    2: (-2.59e-08, -0.029321, 0.23662, -0.57242, 0.74796, -0.31344, -0.51668, 0.87356, -0.52438, 0.11867),
    3: (-3.78e-07, -0.10816, 0.33969, -1.0022, 2.1697, -3.5562, 4.0786, -3.0649, 1.3627, -0.26946),
    4: (5.104e-07, -0.078614, -0.011441, 0.95797, -4.808, 12.884, -20.351, 18.809, -9.4553, 2.005),
    5: (98.9997, 3.9832e-05, 0.24171, -1.4573, 7.0636, -20.577, 37.523, -41.417, 25.092, -6.3944),
    6: (-98.9954, -0.0079546, -0.16541, 1.4232, -6.1472, 17.006, -29.863, 32.287, -19.536, 5.0395),
    7: (22.814, -0.18636, 0.35528, -2.4601, 9.9147, -25.67, 42.472, -43.426, 24.99, -6.2072),
    8: (78.8237, -0.14193, 0.14982, -0.73408, 1.8414, -2.9617, 2.9871, -1.6994, 0.43521, -0.015054),
    9: (2.5168, 0.0089171, -0.022019, 0.14448, -0.7907, 1.833, -2.4805, 2.0483, -0.93725, 0.17926),
    10: (-0.9037, 0.04981, -0.063412, 0.17664, -0.31004, 0.3118, -0.17727, 0.056175, -0.0091966, 0.00059689),
    11: (-8.3061, -0.031055, 0.0026237, -0.0061987, 0.0057458, -0.0020034, 0.0003655, -3.7594e-05, 2.0773e-06, -4.8134e-08),
    12: (-73.777, 0.0094701, -0.034507, 0.023226, -0.0098208, 0.0026893, -0.00047669, 5.2565e-05, -3.261e-06, 8.6735e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.7322, 0.6471, 1.55),  # 1
    (10.1539, 0.04, None),
    (2.7309, 0.23, 1.67),
    (1.841, 0.1482, None),
    (9.9958, 0.4215, 1.55),  # 5
    (-11.7282, 0.3194, None),
    (-6.2475, 0.3, 1.67),
    (-10.2976, 0.3064, None),
    (-2.3927, 0.4673, 1.65),
    (-1.5855, 0.8667, None),  # 10
    (-2.7736, 0.3, 1.54),
    (5.5232, 0.1226, None),
    (INF, 0.356, 1.52),
    (INF, 0.405, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11493731B2/table-10")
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
