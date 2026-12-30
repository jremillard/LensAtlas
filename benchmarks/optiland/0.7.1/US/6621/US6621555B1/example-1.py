"""Lithography lens for 193 nm, NA 0.65, example 1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.193  # um
STOP = 20  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 76.862  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    7: (0.0, 2.689079e-08, -5.292149e-13, 1.962342e-17, 2.767038e-20, 3.787953e-24, 1.184106e-28),
    8: (0.0, -6.588227e-09, -6.091242e-12, -9.30852e-17, 1.893655e-19, 6.022855e-24, 0.0),
    9: (0.0, -3.950276e-08, 1.205981e-11, 5.668382e-15, 1.18323e-19, -7.189714e-23, 0.0),
    10: (0.0, -6.257472e-08, 1.521126e-11, 5.82388e-15, 1.753969e-19, -7.106786e-23, 1.589341e-26),
    18: (0.0, 2.091086e-08, 4.059984e-13, 4.107056e-18, 4.476865e-23, -5.385298e-27, 1.570188e-31),
    21: (0.0, -3.374304e-09, -5.446443e-13, 5.223545e-18, -2.024836e-22, 3.514887e-27, 6.967802e-33),
    23: (0.0, -2.358414e-08, 3.158521e-13, 1.026597e-18, -3.097409e-23, -3.613855e-27, -3.55471e-32),
    29: (0.0, 3.74376e-08, 4.26746e-12, -2.378983e-16, 1.24991e-19, -2.330996e-23, 2.649642e-27),
    30: (0.0, 7.790003e-09, 7.967693e-13, -2.008497e-16, 1.636728e-20, 4.394385e-24, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 11.653, 1.5602),  # 1
    (279.569, 18.972, None),
    (-2622.804, 21.246, 1.5602),
    (-245.2, 1.501, None),
    (334.793, 35.026, 1.5602),  # 5
    (-216.223, 2.884, None),
    (187.902, 30.803, 1.5602),
    (226.893, 60.089, None),
    (-363.644, 9.31, 1.5602),
    (146.213, 69.247, None),  # 10
    (-69.852, 9.31, 1.5602),
    (-2270.363, 24.833, None),
    (-99.616, 10.344, 1.5602),
    (-944.909, 19.845, None),
    (-2244.324, 33.311, 1.5602),  # 15
    (-216.071, 1.001, None),
    (-4280.619, 40.0, 1.5602),
    (-219.092, 1.0, None),
    (618.763, 39.293, 1.5602),
    (-438.165, 191.745, None),  # 20
    (293.474, 49.892, 1.5602),
    (7080.234, 12.874, None),
    (268.232, 36.978, 1.5602),
    (10845.65, 11.212, None),
    (202.627, 31.642, 1.5602),  # 25
    (570.37, 2.341, None),
    (189.128, 46.339, 1.5602),
    (104.346, 22.351, None),
    (186.597, 25.796, 1.5602),
    (-3797.323, 52.3, None),  # 30
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6621555B1/example-1")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE)
# The patent leaves out the minus sign.
out["magnification"] = abs(magnification(lens))
print(json.dumps(out))
