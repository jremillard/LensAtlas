"""Zoom lens, 18 elements, 15.502 to 213.041 mm, f/2.48 to 3.52. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16
EPD = 0.78  # no value depends on it

POSITIONS = {  # object distance, d6, d8, d15, d26, d31
    1: (INF, 1.574, 1.972, 88.86, 24.719, 3.339),
    2: (INF, 17.742, 70.864, 3.8, 22.663, 5.395),
    3: (1585.769, 17.742, 70.864, 3.8, 8.747, 19.311),
}

ASPHERES = {  # surface: K, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    30: (0.0, -5.6082781e-07, -1.9094403e-08, -1.0883291e-09, 4.2207379e-11, 1.591527e-12, -9.246129e-14, -1.5190569e-15, 5.4183063e-18, -3.4618899e-18, 6.8563459e-20, -1.5137542e-20, -6.5855435e-23, -2.0611413e-23, 2.1387198e-25, 6.9616598e-26, -3.9793937e-27, -7.3787693e-29),
    31: (0.0, 3.217078e-07, -1.8152211e-08, -1.0033448e-09, 4.0829899e-11, -3.3164821e-13, 5.6892771e-14, -3.2913293e-15, -1.1136771e-16, 6.6041803e-18, -3.8729244e-19, -1.1729343e-20, -3.1498378e-22, -4.4314395e-24, -7.7903337e-25, -1.4888967e-26, 1.8149285e-27, 1.0400922e-29),
}  # fmt: skip


def rows(d6, d8, d15, d26, d31):
    """Surfaces 1 to 39: radius, thickness, index."""
    return [
        (192.48221, 3.0, 1.90933),  # 1
        (98.87437, 1.682, None),
        (98.87437, 10.461, 1.43875),
        (1053.37081, 0.2, None),
        (169.42826, 6.917, 1.74606),  # 5
        (713.67134, d6, None),
        (73.77769, 7.751, 1.55032),
        (365.56233, d8, None),
        (212.89287, 1.998, 1.93797),
        (22.48503, 12.628, None),  # 10
        (-103.22504, 5.214, 1.94595),
        (-31.52506, 1.631, 1.90043),
        (66.96822, 0.294, None),
        (42.67536, 4.663, 1.79128),
        (292.93586, d15, None),  # 15
        (INF, 9.891, None),
        (76.31301, 4.568, 1.85),
        (-106.90353, 2.038, None),
        (-46.89961, 3.215, 1.73119),
        (49.23181, 4.776, None),  # 20
        (133.23155, 8.432, 1.52414),
        (-80.70562, 0.495, None),
        (86.63734, 6.905, 1.53551),
        (-44.61622, 1.324, None),
        (-128.38908, 5.262, 1.78573),  # 25
        (75.35967, d26, None),
        (223.8028, 8.624, 1.52414),
        (-35.23632, 1.41, 1.84558),
        (-75.73342, 0.572, None),
        (87.55517, 7.75, 1.58313),  # 30
        (-70.6777, d31, None),
        (-65.35292, 3.749, 1.7973),
        (74.96734, 8.251, 1.55491),
        (-47.89564, 0.2, None),
        (INF, 1.0, 1.51633),  # 35
        (INF, 10.0, None),
        (INF, 63.0, 1.60863),
        (INF, 8.5, 1.51633),
        (INF, 15.804, None),  # 39
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12292554B2/example-11")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, 0.0, *terms],  # starts with r^1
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
lens = build(table, distance=distance)
out["bf_3"] = focus(lens)
print(json.dumps(out))
