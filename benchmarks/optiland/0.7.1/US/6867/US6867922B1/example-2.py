"""Lithography lens for 193 nm, NA 0.65, 4 times smaller, example 2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.193  # um
STOP = 22
EPD = 1.0  # no value depends on it
DISTANCE = 70.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, -8.89977e-08, 4.468913e-12, -6.084916e-17, -3.783704e-22, 7.421051e-25),
    5: (0.0, 9.842755e-09, 4.892032e-13, -6.747952e-18, -8.110711e-22, 9.181608e-27),
    11: (0.0, -1.355522e-07, 3.00493e-11, 2.019333e-15, -6.833401e-19, 4.876491e-23),
    15: (0.0, -7.518484e-08, -8.479227e-12, -1.320534e-15, 6.990086e-20, -4.950373e-23),
    20: (0.0, 1.7596618e-08, 1.555047e-13, -4.699964e-19, -5.339673e-23, -2.68091e-27),
    23: (0.0, -1.206905e-08, -2.26272e-13, 9.28445e-18, 1.832386e-22, -9.584813e-27),
    27: (0.0, 6.500841e-09, 1.034536e-13, -1.82833e-17, -1.247995e-21, -4.922083e-26),
    32: (0.0, -1.844592e-08, 1.601803e-12, -8.642931e-16, -2.787101e-19, 5.61687e-23),
    33: (0.0, 4.100318e-08, 7.653147e-12, -2.748195e-15, 1.526792e-19, 1.903936e-23),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 11.0, 1.5602),  # 1
    (241.459, 89.729, None),
    (259.326, 33.985, 1.5602),
    (-721.262, 15.736, None),
    (839.101, 13.458, 1.5602),  # 5
    (INF, 8.787, None),
    (160.242, 33.59, 1.5602),
    (1214.104, 22.148, None),
    (129.28, 19.364, 1.5602),
    (174.248, 47.364, None),  # 10
    (-141.76, 11.0, 1.5602),
    (908.569, 8.936, None),
    (-164.78, 11.0, 1.5602),
    (93.667, 21.167, None),
    (-132.458, 47.0, 1.5602),  # 15
    (INF, 11.171, None),
    (5830.851, 43.946, 1.5602),
    (-344.619, 37.984, None),
    (568.585, 30.551, 1.5014),
    (-294.579, 20.971, None),  # 20
    (899.021, 24.198, 1.5014),
    (-473.709, 140.955, None),
    (340.419, 22.918, 1.5014),
    (INF, 1.0, None),
    (228.928, 31.111, 1.5014),  # 25
    (2033.762, 1.0, None),
    (215.729, 29.615, 1.5014),
    (745.991, 1.0, None),
    (146.642, 47.0, 1.5602),
    (521.804, 5.774, None),  # 30
    (INF, 16.697, 1.5602),
    (1397.306, 4.364, None),
    (-595.584, 30.479, 1.5602),
    (INF, 35.002, None),  # 34
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6867922B1/example-2")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = abs(magnification(lens))
out["image"] = focus(lens)
out["na_image"] = None  # this program cannot calculate it
print(json.dumps(out))
