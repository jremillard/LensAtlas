"""Lithography lens for 248 nm, 5 times smaller, NA 0.48. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.248  # um
STOP = 31  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 120.0115  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    33: (-1.0, -2.73103e-12, -1.50751e-17, -2.53992e-22, -1.91297e-26),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-161.715, 10.0, 1.508379),  # 1
    (-199.952, 0.1, None),
    (340.968, 10.0, 1.508379),
    (142.471, 11.075, None),
    (354.193, 10.0, 1.508379),  # 5
    (176.097, 12.704, None),
    (1212.997, 18.058, 1.508379),
    (-256.398, 0.1, None),
    (203.59, 20.354, 1.508379),
    (-1353.068, 0.1, None),  # 10
    (175.77, 27.036, 1.508379),
    (-251.16, 0.1, None),
    (1001.806, 10.0, 1.508379),
    (72.058, 23.31, None),
    (-164.443, 10.0, 1.508379),  # 15
    (121.239, 34.141, None),
    (374.728, 10.0, 1.508379),
    (204.012, 37.747, None),
    (178.226, 19.926, 1.508379),
    (-384.487, 0.1, None),  # 20
    (537.059, 11.469, 1.508379),
    (-923.608, 0.1, None),
    (254.543, 10.0, 1.508379),
    (147.932, 23.858, None),
    (-103.925, 10.0, 1.508379),  # 25
    (336.922, 51.251, None),
    (29381.534, 17.922, 1.508379),
    (-291.819, 14.167, None),
    (674.998, 32.585, 1.508379),
    (-203.019, 0.1, None),  # 30
    (INF, 10.0, 1.508379),
    (INF, 0.0, None),
    (27904300.0, 0.0, 10001.0),
    (INF, 0.1, None),
    (439.333, 30.382, 1.508379),  # 35
    (-262.348, 0.1, None),
    (109.366, 30.642, 1.508379),
    (319.908, 7.633, None),
    (186.858, 41.685, 1.508379),
    (56.28, 13.586, None),  # 40
    (124.936, 10.0, 1.508379),
    (72.744, 0.1, None),
    (56.018, 13.034, 1.508379),
    (70.161, 29.956, None),
    (77.762, 10.0, 1.508379),  # 45
    (51.774, 0.313, None),
    (46.306, 20.929, 1.508379),
    (-173.472, 3.236, None),
    (-102.641, 10.0, 1.508379),
    (-308.947, 12.00074, None),  # 50
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5623365A/example-1")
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
out["na_image"] = None  # this program cannot calculate it
out["track"] = None  # this program cannot calculate it
print(json.dumps(out))
