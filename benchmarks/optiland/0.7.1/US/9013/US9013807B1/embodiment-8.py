"""Miniature camera lens, 6 elements, 3.46 mm, f/2.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-10.984, -0.038429, -0.054201, -0.021477, -0.0080445, -0.017397, -0.013204),
    3: (-11.901, -0.075363, -0.080226, 0.035584, -0.011711, -0.019402, 0.0027715),
    4: (-20.0, 0.018385, -0.027817, 0.02127, -0.021348, 0.02126, -0.0067191),
    5: (-31.086, 0.030579, -0.0038022, 0.0072656, -0.022604, 0.016746, -0.0034339),
    6: (-17.247, -0.10415, 0.0097417, 0.021687, -0.015092, 0.0043605, 0.0),
    7: (-8.2791, -0.076144, -0.018714, 0.0085844, -0.003823, 4.6664e-05, 0.0),
    8: (-7.71, 0.0049691, -0.006544, -0.020837, 0.014157, -0.0046125, 0.00049493),
    9: (-3.3035, -0.038915, 0.0092719, -0.0010185, -0.00034991, 0.00035452, 0.0),
    10: (-20.0, 0.02215, -0.011249, 2.5391e-06, -0.00023472, 3.7683e-05, 0.0),
    11: (1.2658, -0.019673, 0.013919, -0.011168, 0.0031884, -0.00044142, 2.6692e-05),
    12: (-1.0, -0.13795, 0.015666, 0.0012849, -0.0002851, -9.6234e-06, 2.6615e-06),
    13: (-3.1045, -0.061241, 0.010719, -0.0010586, 4.6111e-05, 2.0002e-06, -4.2111e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.049, None),  # 1
    (4.004, 0.569, 1.544),
    (-2.617, 0.096, None),
    (-19.41, 0.265, 1.634),
    (3.363, 0.379, None),  # 5
    (5.527, 0.485, 1.544),
    (8.136, 0.489, None),
    (-4.586, 0.727, 1.544),
    (-0.914, 0.12, None),
    (-47.281, 0.28, 1.64),  # 10
    (5.655, 0.1, None),
    (1.656, 0.28, 1.544),
    (0.742, 0.75, None),
    (INF, 0.21, 1.517),
    (INF, 0.313, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9013807B1/embodiment-8")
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
