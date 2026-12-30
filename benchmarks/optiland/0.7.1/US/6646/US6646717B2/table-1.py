"""Aspheric lithography lens for 193 nm, NA 0.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.193  # um
STOP = 19
EPD = 1.0  # no value depends on it
DISTANCE = 64.4  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, -1.114212e-07, 1.060175e-11, -7.279118e-16, 4.276504e-20, -7.962637e-25),
    3: (0.0, -7.330288e-08, 1.877977e-11, -1.654304e-15, 1.154005e-19, -3.6362e-24),
    7: (0.0, 1.794366e-08, -1.74662e-12, 2.819556e-16, -1.250857e-20, 4.866995e-25),
    11: (0.0, -1.072701e-07, -1.342596e-12, 7.030022e-16, 5.449568e-20, 5.143056e-23),
    17: (0.0, -1.232061e-08, 1.881693e-12, 2.948112e-17, -2.584618e-21, 1.22952e-26),
    23: (0.0, 5.143208e-09, 1.895658e-13, -2.954221e-18, 5.204719e-23, -5.427645e-28),
    32: (0.0, 2.598613e-08, 5.14141e-12, -1.743487e-16, 4.963194e-20, -1.94737e-23),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 21.483, 1.5602),  # 1
    (-234.177, 32.837, None),
    (-217.725, 11.0, 1.5602),
    (417.996, 33.85, None),
    (INF, 22.468, 1.5602),  # 5
    (-187.357, 0.7, None),
    (146.365, 26.864, 1.5602),
    (2044.655, 74.989, None),
    (-217.939, 11.0, 1.5602),
    (218.942, 19.185, None),  # 10
    (-111.2, 11.0, 1.5602),
    (162.388, 83.304, None),
    (4095.07, 42.51, 1.5602),
    (-165.0, 0.7, None),
    (203.723, 45.798, 1.5602),  # 15
    (-760.044, 82.34, None),
    (-193.459, 11.0, 1.5602),
    (188.694, 20.034, None),
    (INF, 68.08, None),
    (-2875.458, 19.965, 1.5602),  # 20
    (-387.83, 0.7, None),
    (366.325, 37.399, 1.5602),
    (-613.82, 45.002, None),
    (243.386, 40.478, 1.5602),
    (-4311.737, 0.7, None),  # 25
    (181.915, 35.797, 1.5602),
    (981.126, 0.7, None),
    (119.183, 27.705, 1.5602),
    (256.81, 9.045, None),
    (770.652, 11.0, 1.5602),  # 30
    (80.0, 10.112, None),
    (122.097, 47.0, 1.5602),
    (275.295, 30.8535, None),  # 33
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6646717B2/table-1")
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
out["magnification"] = abs(magnification(lens))
out["na_image"] = None  # this program cannot calculate it
print(json.dumps(out))
