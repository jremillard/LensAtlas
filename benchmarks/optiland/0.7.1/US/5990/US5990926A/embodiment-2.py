"""Lithography lens for 248 nm, NA 0.6, embodiment 2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.2484  # um
STOP = 27
EPD = 1.0  # no value depends on it
DISTANCE = 100.0  # of the object

ASPHERES = {  # surface: K, A6, A8, A10
    17: (-3.385884, -1.66654e-12, 1.48325e-16, -3.48675e-21),
    20: (-0.520717, -7.10503e-12, -5.60191e-16, 3.24131e-20),
    23: (-0.617002, -1.37383e-12, -5.41984e-17, -4.20549e-21),
    32: (-1.523628, 2.8431e-13, -1.55055e-17, -4.06815e-22),
    35: (5.379822, -5.28964e-12, -4.8813e-16, -1.06529e-19),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 33.948263, 1.508379),  # 1
    (-334.35529, 1.078791, None),
    (371.01033, 21.177078, 1.508379),
    (-590.19655, 0.5, None),
    (249.20108, 23.691747, 1.508379),  # 5
    (-580.93892, 0.5, None),
    (212.90881, 38.012588, 1.508379),
    (90.63568, 19.820913, None),
    (-223.85301, 12.5, 1.508379),
    (103.70537, 23.2604, None),  # 10
    (-101.61325, 12.5, 1.508379),
    (432.01891, 38.781754, None),
    (-362.46092, 26.770591, 1.508379),
    (-133.94643, 0.519919, None),
    (INF, 32.479806, 1.508379),  # 15
    (-178.44584, 0.5, None),
    (191.54849, 38.998626, 1.508379),
    (-382.82415, 3.093245, None),
    (150.30578, 42.539416, 1.508379),
    (73.366, 36.991882, None),  # 20
    (-200.4261, 12.5, 1.508379),
    (173.80717, 30.169201, None),
    (-106.68301, 45.0, 1.508379),
    (-178.61121, 0.758889, None),
    (1082.82136, 28.701498, 1.508379),  # 25
    (-253.21379, 15.0, None),
    (INF, 39.663403, None),
    (283.43403, 30.880092, 1.508379),
    (-1831.68207, 43.80289, None),
    (221.87446, 29.452265, 1.508379),  # 30
    (1111.11119, 3.79481, None),
    (199.98231, 27.115077, 1.508379),
    (933.09671, 47.43535, None),
    (91.69502, 43.957072, 1.508379),
    (220.21678, 13.95739, None),  # 35
    (INF, 36.611774, 1.508379),
    (INF, 21.535202, None),  # 37
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5990926A/embodiment-2")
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
