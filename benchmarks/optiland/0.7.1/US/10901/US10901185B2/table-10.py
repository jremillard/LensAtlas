"""Miniature camera lens, 6 elements, 1.06 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.053  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    3: (-27.0475, -0.098723, -0.1603, 0.67445, -0.075105, -9.6099, 41.525, -82.963, 82.408, -32.719),
    4: (-0.1311, -0.22667, -1.2518, 39.107, -385.52, 1968.2, -4651.2, 1107.2, 13913.0, -16819.0),
    6: (-2.9227, -0.27251, 1.7208, -25.223, 321.45, -2780.4, 15109.0, -49831.0, 90347.0, -68610.0),
    7: (-1.9448, 1.9199, -21.534, 157.76, -917.66, 4134.0, -13392.0, 28173.0, -33804.0, 17423.0),
    8: (-7.3665, 0.97723, -14.612, 81.274, -244.46, 343.0, 332.24, -3069.9, 7157.7, -6119.0),
    9: (-3.7225, -0.87971, 8.8871, -65.963, 334.16, -1129.7, 2553.2, -3755.7, 3275.2, -1286.4),
    10: (-6.5089, -1.1781, 10.465, -60.959, 252.95, -760.55, 1653.1, -2429.8, 2118.1, -816.9),
    11: (25.1046, -0.99933, 4.4231, -25.009, 129.71, -448.86, 987.22, -1334.7, 1027.8, -348.3),
    12: (-2.9139, -0.40599, 1.84, -17.043, 64.576, -132.02, 158.95, -112.68, 43.588, -7.1141),
    13: (-0.3646, 0.3138, -3.7091, 8.8798, -12.177, 10.479, -5.8431, 2.1001, -0.44991, 0.043036),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (8.5914, 0.45, 1.59),  # 1
    (1.04, 0.7805, None),
    (-4.9717, 1.0, 1.67),
    (-3.534, 0.0748, None),
    (INF, 0.0567, None),  # 5
    (1.2261, 0.6215, 1.55),
    (-0.6181, 0.0532, None),
    (-0.9625, 0.22, 1.65),
    (1.1319, 0.0733, None),
    (1.7601, 0.5023, 1.55),  # 10
    (-4.2765, 0.3101, None),
    (0.8652, 0.3269, 1.54),
    (1.0954, 0.5504, None),
    (INF, 0.2096, 1.52),
    (INF, 0.1222, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10901185B2/table-10")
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


def focal_length(lens):
    return value(lens.paraxial.f2())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
