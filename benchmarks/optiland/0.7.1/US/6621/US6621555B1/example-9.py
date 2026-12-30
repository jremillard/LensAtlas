"""Lithography lens for 193 nm, NA 0.65, example 9. Optiland 0.7.1.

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
DISTANCE = 70.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 1.17939e-07, -2.481342e-12, -8.514994e-16, -5.507741e-21, 4.244235e-23, 1.894592e-27),
    2: (0.0, 1.984808e-09, -2.379609e-12, -1.277691e-15, 2.269844e-19, 2.746013e-23, 6.870822e-28),
    3: (0.0, -6.127062e-08, -2.439639e-11, 4.940348e-15, 1.783844e-19, -3.758891e-23, -1.387715e-26),
    4: (0.0, 1.351928e-07, -2.155565e-11, 4.979933e-15, -2.254154e-20, -1.550011e-22, 1.237198e-26),
    9: (0.0, -1.029855e-08, 4.222175e-13, 9.252409e-16, -3.320195e-20, -2.287173e-23, 1.356755e-27),
    10: (0.0, -1.647436e-08, -6.863313e-12, 2.498019e-16, 3.078894e-21, -4.351537e-23, 6.281604e-28),
    33: (0.0, -7.87267e-08, 3.170754e-12, 7.552635e-16, 1.26543e-18, -3.54133e-22, 7.175493e-26),
    34: (0.0, 5.393494e-07, 1.483362e-10, 4.549512e-14, 5.826949e-17, -4.706812e-20, 3.185353e-23),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (426.303, 22.143, 1.5602),  # 1
    (-293.27, 44.991, None),
    (-239.063, 12.287, 1.5602),
    (193.554, 56.615, None),
    (8175.282, 27.396, 1.5602),  # 5
    (-172.317, 0.7, None),
    (485.638, 29.517, 1.5602),
    (-226.633, 62.198, None),
    (-543.539, 11.0, 1.5602),
    (98.865, 29.468, None),  # 10
    (-166.56, 11.0, 1.5602),
    (579.649, 35.061, None),
    (804.055, 34.406, 1.5602),
    (-152.871, 0.7, None),
    (163.018, 31.782, 1.5602),  # 15
    (-1638.88, 46.14, None),
    (-383.725, 11.0, 1.5602),
    (151.783, 30.642, None),
    (-147.895, 15.264, 1.5602),
    (335.023, 21.043, None),  # 20
    (1046.74, 35.362, 1.5602),
    (-250.766, 9.458, None),
    (720.726, 25.727, 1.5602),
    (-397.727, 94.567, None),
    (980.555, 34.089, 1.5602),  # 25
    (-357.146, 0.7, None),
    (133.0, 50.773, 1.5602),
    (386.552, 0.918, None),
    (107.997, 41.164, 1.5602),
    (169.965, 13.455, None),  # 30
    (539.514, 19.429, 1.5602),
    (106.461, 0.7, None),
    (92.023, 41.003, 1.5602),
    (110.938, 29.302, None),  # 34
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6621555B1/example-9")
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
