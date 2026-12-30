"""Lithography lens for 248 nm, NA 0.6, embodiment 5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.2484  # um
STOP = 29
EPD = 1.0  # no value depends on it
DISTANCE = 100.0  # of the object

ASPHERES = {  # surface: K, A6, A8, A10
    25: (0.1265, 6.53855e-13, -4.25098e-18, -7.60847e-21),
    35: (8.855726, -7.00941e-13, -1.28246e-17, -1.19516e-22),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 12.5, 1.508379),  # 1
    (242.45543, 11.901451, None),
    (523.34812, 25.803003, 1.508379),
    (-260.42208, 0.57165, None),
    (751.47064, 18.161301, 1.508379),  # 5
    (-691.38443, 0.567617, None),
    (214.08891, 33.402776, 1.508379),
    (-294.00765, 7.707797, None),
    (225.55406, 29.656696, 1.508379),
    (101.9873, 20.846916, None),  # 10
    (-240.00452, 12.5, 1.508379),
    (125.76214, 23.095969, None),
    (-112.80432, 12.5, 1.508379),
    (325.0093, 56.353855, None),
    (INF, 37.842296, 1.508379),  # 15
    (-153.10472, 0.534776, None),
    (320.52016, 34.344395, 1.508379),
    (-449.19096, 0.5, None),
    (214.97055, 27.921348, 1.508379),
    (1750.64986, 0.5, None),  # 20
    (127.11401, 41.248269, 1.508379),
    (92.86094, 33.145657, None),
    (-223.01006, 12.5, 1.508379),
    (149.08126, 26.927815, None),
    (-131.0159, 17.77972, 1.508379),  # 25
    (949.33234, 17.386703, None),
    (INF, 26.291296, 1.508379),
    (-212.8272, 15.021418, None),
    (INF, 54.155436, None),
    (1183.61305, 35.578138, 1.508379),  # 30
    (-250.7679, 0.585444, None),
    (286.36467, 37.260794, 1.508379),
    (-746.99677, 0.50261, None),
    (134.09081, 43.525058, 1.508379),
    (636.06254, 12.0861, None),  # 35
    (-804.77784, 26.858931, 1.508379),
    (1458.66326, 54.507205, None),
    (79.04295, 36.170213, 1.508379),
    (173.82937, 4.789257, None),
    (-704.11819, 21.467883, 1.508379),  # 40
    (INF, 15.0, None),  # 41
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5990926A/embodiment-5")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^2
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
