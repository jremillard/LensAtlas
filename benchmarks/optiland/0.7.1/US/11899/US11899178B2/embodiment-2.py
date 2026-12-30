"""Miniature camera lens, 6 elements, 8.95 mm, f/1.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.46  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (0.0, -0.00044135, -5.154e-05, 3.6249e-05, -2.4144e-05, 9.0485e-06, -2.2421e-06, 3.8603e-07, -4.7255e-08, 4.1356e-09),
    3: (0.0, 0.0078485, -0.0032634, 0.00039837, 6.0189e-05, -3.2874e-05, 6.3842e-06, -7.3891e-07, 5.5173e-08, -2.5963e-09),
    4: (0.0, 0.015281, -0.0060806, 0.002034, -0.00101, 0.00044669, -0.00013455, 2.7435e-05, -3.8885e-06, 3.8904e-07),
    5: (0.0, 0.01988, -0.015784, 0.0161, -0.012524, 0.006031, -0.0018248, 0.00034834, -3.901e-05, 1.5747e-06),
    6: (0.0, 0.011837, -0.015366, 0.018844, -0.015129, 0.0075108, -0.0024157, 0.00051889, -7.4786e-05, 7.0196e-06),
    7: (0.0, -0.00034153, 0.0014908, -0.00088837, 0.00037573, -0.00018326, 8.2734e-05, -2.7781e-05, 6.5988e-06, -1.1032e-06),
    8: (0.0, -0.023012, 0.0029213, 0.0028706, -0.0060383, 0.0060773, -0.0040244, 0.001884, -0.00063827, 0.000157),
    9: (0.0, -0.033357, 0.0045446, -0.0025368, 0.0046079, -0.0094761, 0.011918, -0.0096703, 0.005325, -0.0020387),
    10: (0.0, -0.01284, -0.0048365, 0.0078193, -0.010734, 0.0063159, 0.0017742, -0.0062618, 0.0053764, -0.0026373),
    11: (0.0, -0.023161, 0.0023396, 0.021284, -0.048771, 0.064858, -0.058859, 0.0379, -0.017568, 0.0058734),
    12: (0.0, -0.047357, 0.014472, 0.015569, -0.035335, 0.040331, -0.030937, 0.016769, -0.0065308, 0.001833),
    13: (0.0, -0.047827, 0.020708, -0.013901, 0.010153, -0.0056546, 0.0019446, -0.00025219, -9.976e-05, 6.2491e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -1.9981, None),  # 1
    (4.6684, 2.1004, 1.54),
    (13.2739, 0.238, None),
    (5.5497, 0.5324, 1.68),
    (3.5623, 0.0469, None),  # 5
    (3.3717, 1.7483, 1.54),
    (17.6022, 0.6252, None),
    (3.8598, 0.5148, 1.67),
    (2.1534, 1.3878, None),
    (-99.77, 1.2, 1.68),  # 10
    (-4.735, 0.3993, None),
    (-38.1962, 1.0444, 1.68),
    (5.2379, 0.3793, None),
    (INF, 0.21, 1.52),
    (INF, 0.2933, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11899178B2/embodiment-2")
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
