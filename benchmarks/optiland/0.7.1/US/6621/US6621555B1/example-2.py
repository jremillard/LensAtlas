"""Lithography lens for 193 nm, NA 0.65, example 2. Optiland 0.7.1.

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
DISTANCE = 76.729  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    7: (0.0, 2.602087e-08, -9.861657e-13, 1.543773e-16, 3.406696e-20, 8.828934e-24, 6.065203e-29),
    8: (0.0, -4.996999e-09, -7.964895e-12, 3.960131e-16, 2.894002e-19, 8.27796e-24, 0.0),
    9: (0.0, -9.044863e-08, 1.795894e-11, 1.168555e-14, -1.916381e-19, -1.939457e-22, 0.0),
    10: (0.0, -9.122145e-08, 2.63866e-11, 1.484569e-14, -3.164586e-19, 1.54981e-22, 1.589349e-26),
    17: (0.0, -2.313834e-09, 4.776923e-13, -1.219135e-17, -8.487163e-22, 2.904456e-26, 0.0),
    18: (0.0, 1.619892e-08, 6.583868e-13, 5.134005e-18, -1.010684e-23, -7.20105e-26, 2.156004e-30),
    21: (0.0, -2.460447e-08, -8.025827e-14, 5.851226e-19, -6.974895e-23, -8.625227e-27, 8.632202e-32),
    22: (0.0, 4.392679e-09, 1.790428e-13, -3.31643e-18, -7.037122e-23, -2.921158e-28, 0.0),
    27: (0.0, 6.116374e-09, 1.014227e-11, -1.144411e-16, -1.547734e-19, 2.856544e-23, -1.501637e-27),
    28: (0.0, -3.758336e-08, 2.767725e-11, -1.049151e-14, 2.230695e-18, -2.036432e-22, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 10.63, 1.5602),  # 1
    (262.778, 21.348, None),
    (-2352.332, 24.105, 1.5602),
    (-235.727, 3.497, None),
    (335.785, 34.929, 1.5602),  # 5
    (-219.548, 1.21, None),
    (174.011, 30.803, 1.5602),
    (223.533, 58.374, None),
    (-721.643, 9.31, 1.5602),
    (117.483, 67.811, None),  # 10
    (-72.728, 9.31, 1.5602),
    (2719.24, 25.453, None),
    (-98.805, 10.344, 1.5602),
    (-727.917, 19.799, None),
    (-988.788, 34.866, 1.5602),  # 15
    (-181.841, 1.0, None),
    (-63212.427, 38.988, 1.5602),
    (-248.015, 1.0, None),
    (652.25, 39.209, 1.5602),
    (-381.746, 204.164, None),  # 20
    (237.211, 51.746, 1.5602),
    (-534.246, 11.973, None),
    (175.589, 33.761, 1.5602),
    (457.536, 2.163, None),
    (173.823, 45.901, 1.5602),  # 25
    (104.356, 22.473, None),
    (183.135, 47.09, 1.5602),
    (-18395.03, 41.19472, None),  # 28
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6621555B1/example-2")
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
