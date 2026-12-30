"""Miniature camera lens, 7 elements, 1.43 mm, f/2.39. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.07  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-3.9142, -0.12148, 0.030469, 0.0, 0.0, 0.0),
    2: (-0.8996, -0.039029, 0.32329, 0.0, 0.0, 0.0),
    3: (0.0, 0.068402, -0.31175, 0.41208, -0.29149, 0.0),
    4: (0.0, -0.84807, 1.5795, -1.8909, 1.1194, 0.0),
    5: (-10.0, -0.20465, -0.78586, 1.2098, -1.0081, 0.0),
    6: (-9.2225, 0.48573, -2.3392, 3.6263, -2.9735, 0.0),
    7: (-1.8066, 0.15457, 0.029181, 0.22202, 0.0, 0.0),
    8: (-4.9187, -0.25289, 0.42498, 0.09087, 0.0, 0.0),
    10: (-10.0, -0.27258, 0.25577, -0.30627, -2.0493, 0.0),
    11: (-10.0, 0.13769, 0.048072, -0.47434, 0.75325, 0.0),
    12: (-3.6312, -0.036038, 1.1432, -2.9295, 3.9103, -2.5112),
    13: (-10.0, 0.019185, 0.91504, -0.61013, -0.28246, 0.0),
    14: (-2.9887, -0.33177, 0.19923, -0.062106, 0.0037199, 0.0),
    15: (-2.726, -0.29613, 0.16988, -0.062986, 0.0066466, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.1986, 0.2, 1.55),  # 1
    (0.509, 0.8262, None),
    (-4.2865, 0.2508, 1.67),
    (-279.9687, 0.03, None),
    (1.3539, 0.2386, 1.67),  # 5
    (2.0189, 0.03, None),
    (1.122, 0.4165, 1.55),
    (-1.5343, -0.0829, None),
    (INF, 0.2554, None),
    (31.0164, 0.2, 1.67),  # 10
    (1.3733, 0.0699, None),
    (2.1987, 0.3071, 1.55),
    (-4.4774, 0.5103, None),
    (0.9574, 0.2275, 1.55),
    (0.8934, 0.4278, None),  # 15
    (INF, 0.21, 1.52),
    (INF, 0.3827, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11092783B2/table-10")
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
