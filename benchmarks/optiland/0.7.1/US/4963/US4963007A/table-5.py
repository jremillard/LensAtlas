"""Projection television lens fully corrected for color, 6 lenses, f = 113.8 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d4, d8
    1: (1102.0, 18.98, 22.09),
    2: (1273.0, 20.5, 19.04),
    3: (2271.0, 24.81, 10.79),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 3.7138e-08, -2.6219e-11, 2.3371e-14, -4.0549e-18, -5.7581e-22, 3.7161e-25),
    2: (0.0, -2.8674e-07, 3.0963e-11, 1.4473e-14, 1.6963e-17, -8.4215e-21, 3.6035e-25),
    3: (0.0, 4.2304e-07, 6.6225e-11, -8.9951e-15, -6.1368e-18, -1.2988e-21, 1.42e-25),
    4: (0.0, 1.0031e-06, 8.3141e-11, 2.8007e-14, -2.0575e-17, 4.4543e-21, 2.7305e-24),
    7: (0.0, -6.3512e-08, 1.5646e-10, -8.7382e-14, 3.0696e-17, -9.3757e-21, 1.1178e-24),
    8: (0.0, 3.1335e-07, 2.5228e-10, -7.7793e-14, 4.1139e-17, -9.916e-21, 1.6425e-24),
    9: (0.0, 2.3544e-07, -1.174e-10, 5.3503e-14, -3.4734e-17, 2.6122e-22, 4.5851e-24),
    10: (0.0, 1.569e-07, -1.1252e-10, 2.659e-14, -2.7785e-17, -6.5235e-21, 7.1119e-24),
    11: (0.0, -1.1893e-06, 5.8553e-10, 2.9907e-14, -2.5989e-17, -2.2814e-20, 1.3396e-23),
}  # fmt: skip


def rows(d4, d8):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (79.208, 26.0, 1.49354),  # 1
        (620.7167, 6.2518, None),
        (-187.0779, 8.0, 1.59495),
        (863.5535, d4, None),
        (87.2949, 25.5, 1.64128),  # 5
        (-198.4495, 0.2, None),
        (864.7596, 8.0, 1.59495),
        (100.0126, d8, None),
        (164.8389, 14.0, 1.49354),
        (-543.7059, 43.8086, None),  # 10
        (-53.9053, 4.0, 1.49354),
        (-61.0, 8.7, 1.439),
        (INF, 6.5, 1.539),
        (INF, -0.0003, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4963007A/table-5")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
lens = build(table, distance=distance)
out["magnification_1"] = magnification(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
lens = build(table, distance=distance)
out["magnification_3"] = magnification(lens)
print(json.dumps(out))
