"""Lithography lens for 193 nm, NA 0.65, example 8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.193  # um
STOP = 28  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 65.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.0, 2.751774e-08, -1.770975e-12, 4.13813e-16, -3.614801e-21, 4.102479e-24, -7.556172e-28),
    5: (0.0, 1.175464e-08, -2.132585e-11, -2.48564e-15, 3.535714e-19, 9.142663e-23, -1.206849e-26),
    6: (0.0, 2.045218e-07, -2.001742e-11, -4.217326e-15, -8.965853e-19, 4.937104e-22, -4.929568e-26),
    11: (0.0, 2.891834e-08, 4.645221e-12, -1.114191e-17, -3.826417e-20, 1.329561e-24, 2.686166e-29),
    22: (0.0, 1.029482e-09, -2.160423e-14, 1.886393e-20, 1.290161e-22, -6.30131e-27, 1.073452e-31),
    31: (0.0, -5.277072e-09, 1.078635e-15, 3.853875e-18, -9.041445e-23, -2.442106e-26, 1.631503e-30),
    32: (0.0, 1.288563e-10, 1.294359e-13, 3.817123e-18, 1.912098e-24, -2.856921e-26, 1.805409e-30),
    37: (0.0, 4.179479e-09, 2.916225e-12, 1.437591e-16, 1.965879e-19, -4.239874e-23, 7.557044e-27),
    38: (0.0, 2.193704e-07, 3.82186e-11, 9.758402e-15, 3.844117e-18, -1.36415e-21, 9.820195e-25),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-103485.23, 17.433, 1.5602),  # 1
    (-201.292, 0.8, None),
    (370.683, 17.976, 1.5602),
    (-407.2, 30.0, None),
    (-456.784, 11.0, 1.5602),  # 5
    (145.86, 16.51, None),
    (-503.955, 11.0, 1.5602),
    (203.717, 34.0, None),
    (-424.708, 21.358, 1.5602),
    (-129.351, 0.8, None),  # 10
    (801.838, 28.215, 1.5602),
    (-175.733, 20.0, None),
    (159.132, 11.676, 1.5602),
    (100.036, 23.873, None),
    (-515.415, 11.0, 1.5602),  # 15
    (178.045, 27.455, None),
    (-115.893, 11.0, 1.5602),
    (541.607, 40.357, None),
    (-1434.439, 37.615, 1.5602),
    (-151.851, 0.8, None),  # 20
    (358.551, 36.516, 1.5602),
    (-463.136, 0.8, None),
    (165.301, 40.791, 1.5602),
    (1423.496, 53.909, None),
    (-2299.149, 11.0, 1.5602),  # 25
    (121.688, 38.458, None),
    (-170.387, 11.0, 1.5602),
    (283.691, 43.497, None),
    (772.565, 47.0, 1.5602),
    (-258.987, 35.908, None),  # 30
    (377.097, 34.035, 1.5602),
    (-636.486, 0.8, None),
    (184.387, 37.63, 1.5602),
    (702.528, 5.509, None),
    (150.0, 44.788, 1.5602),  # 35
    (253.503, 29.946, None),
    (99.159, 47.0, 1.5602),
    (110.423, 43.545, None),  # 38
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6621555B1/example-8")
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
