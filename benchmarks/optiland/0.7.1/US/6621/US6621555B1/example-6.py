"""Lithography lens for 193 nm, NA 0.65, example 6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.193  # um
STOP = 21  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 98.214  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (-2.147054, 2.855743e-08, -1.036774e-12, 1.275547e-16, 4.593414e-20, -9.393944e-25, 1.747211e-27),
    4: (0.0, 1.336794e-08, -1.397714e-12, 3.702893e-16, 6.224425e-20, 1.068921e-26, 1.606181e-27),
    9: (-0.2089679, 1.000595e-08, 7.735659e-12, 1.330938e-15, 3.122334e-19, -8.18952e-23, 5.998644e-27),
    10: (1.063518, 1.481255e-08, 1.699184e-12, 5.097592e-16, 4.237075e-20, -5.874433e-23, 6.722456e-27),
    13: (-1.680764, -5.776339e-09, -1.14844e-12, -2.490235e-17, -5.24206e-22, -4.318772e-26, 1.62681e-30),
    14: (1.88596, -7.212811e-09, -4.316706e-13, -2.408691e-17, 1.071687e-22, 1.396749e-26, -1.796726e-30),
    19: (-3.574249, 2.409944e-08, 4.315636e-13, -3.840839e-16, 1.186363e-19, 1.073154e-23, -1.635891e-27),
    20: (0.09429294, -3.335778e-10, -1.425263e-11, -6.427809e-16, 9.891731e-20, 3.76824e-24, -1.287764e-27),
    21: (21.84806, 1.253508e-09, 6.846267e-14, 1.221954e-18, 3.386655e-23, -6.771036e-27, 9.395056e-32),
    22: (-0.005933867, 1.096606e-08, 1.175524e-13, 5.758625e-18, 1.039016e-22, -6.969503e-27, -1.902148e-31),
    25: (-0.3712593, -8.843257e-09, -4.036554e-13, 2.210059e-18, -1.172535e-22, 6.340859e-28, -9.453066e-32),
    26: (-5.741502, 1.687149e-10, 2.510453e-14, -2.894874e-18, 1.807084e-22, -6.85556e-27, 5.347354e-32),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (66506.43, 20.534, 1.5602),  # 1
    (-200.815, 1.0, None),
    (247.178, 24.228, 1.5602),
    (-1273.958, 1.799, None),
    (171.546, 22.308, 1.5602),  # 5
    (98.98, 17.896, None),
    (1182.942, 11.0, 1.5602),
    (159.619, 19.222, None),
    (-182.74, 11.0, 1.5602),
    (207.068, 86.213, None),  # 10
    (500.819, 43.015, 1.5602),
    (-240.019, 1.0, None),
    (319.058, 41.291, 1.5602),
    (-365.817, 1.0, None),
    (229.84, 28.376, 1.5602),  # 15
    (-8803.339, 46.316, None),
    (-264.505, 11.0, 1.5602),
    (184.159, 18.143, None),
    (-269.21, 11.0, 1.5602),
    (112.292, 140.901, None),  # 20
    (1504.03, 27.617, 1.5014),
    (-325.399, 1.0, None),
    (287.965, 37.52, 1.5014),
    (-1646.618, 63.842, None),
    (291.973, 40.105, 1.5014),  # 25
    (-599.669, 1.0, None),
    (178.529, 32.02, 1.5014),
    (557.997, 1.0, None),
    (120.0, 47.0, 1.5602),
    (80.443, 8.223, None),  # 30
    (98.682, 46.988, 1.5602),
    (164.043, 38.229, None),  # 32
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6621555B1/example-6")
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
