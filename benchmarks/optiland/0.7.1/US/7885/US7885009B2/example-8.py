"""Projection lens, 5 elements, 6.4 mm, f/3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.32  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    1: (-1.0, 0.0072134, 5.0189e-05, -0.00062914, 0.00038302, -9.7742e-05, -1.8169e-05, 9.3853e-06, 6.892e-07, -3.0041e-07, -9.844e-08, 1.0111e-08, 6.3934e-09, -9.2132e-10, -1.9609e-24, -6.3418e-25, -7.3302e-27, -7.2763e-29, -7.2763e-31),
    2: (-1.0, 0.016354, -0.015431, 0.015172, -0.0078508, 0.0019537, -3.9272e-05, -7.7878e-05, -1.3784e-06, 9.149e-06, -3.6329e-06, 1.0247e-06, -1.3269e-07, 7.5887e-22, -3.5237e-22, -7.001e-25, -7.2763e-27, -7.2763e-29, -7.2763e-31),
    9: (-1.0, 0.0018502, -0.00029779, -0.00043158, 0.00017281, -3.835e-06, -5.5181e-06, -6.2965e-08, 1.0067e-07, 2.2388e-08, 2.5782e-10, -6.5454e-10, -1.2925e-10, 6.0275e-12, 5.5646e-12, -4.8643e-13, 3.354e-24, 7.0703e-30, -9.331e-31),
    10: (-1.0, 0.0018419, -0.00054729, 0.00025258, -0.0001437, 3.9651e-05, -1.8376e-06, -4.4841e-07, -3.3491e-08, -3.9143e-09, 2.1208e-09, 5.7654e-10, 1.3104e-11, -1.5755e-11, -3.123e-12, 4.9574e-13, 2.2098e-58, -1.1834e-30, -6.0605e-32),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-26.282, 1.0, 1.5687),  # 1
    (3.871, 3.039, None),
    (9.878, 4.431, 1.7283),
    (-13.691, 1.107, None),
    (INF, 1.935, None),  # 5
    (-32.17, 2.884, 1.8467),
    (8.622, 3.506, 1.497),
    (-9.63, 3.356, None),
    (20.777, 4.249, 1.5687),
    (-9.474, 0.944, None),  # 10
    (INF, 13.6, 1.5163),
    (INF, 0.01292603, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7885009B2/example-8")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
