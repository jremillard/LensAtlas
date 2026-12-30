"""Focusable projection lens for large screens, cathode ray tube, 133-136 mm, F/1.07-1.14, table 1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5461  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d2, d14, d18
    1: (2008.86, 9.598, 15.483, -0.005),
    2: (3214.0, 8.373, 12.437, 0.006),
    3: (7972.56, 7.047, 9.599, 0.002),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -4.9873e-08, -5.5387e-11, 1.0693e-15, -8.7256e-19, -2.5226e-22, 7.1829e-26),
    2: (0.0, 1.0781e-07, -7.255e-11, 1.9791e-16, 6.1396e-19, -1.264e-22, 3.2361e-26),
    3: (0.0, -1.1549e-06, 1.0513e-10, -1.0901e-14, 1.0975e-18, 3.0961e-22, -7.7844e-26),
    4: (0.0, -1.6679e-06, 1.4557e-10, 2.2439e-15, -5.5246e-18, 8.562e-22, -6.1465e-26),
    11: (0.0, 5.9606e-07, -1.4945e-10, 5.4336e-14, -2.5931e-17, 6.0005e-21, -9.4892e-25),
    12: (0.0, 8.4395e-07, -1.0253e-11, -9.974e-14, 6.5104e-17, -2.648e-20, 7.5907e-25),
    13: (0.0, -3.6755e-06, 1.1736e-11, 2.2425e-13, -2.6703e-16, -4.1654e-21, 3.2881e-23),
    14: (0.0, -3.3981e-06, 5.0606e-10, 4.2038e-15, -2.029e-16, 9.2628e-20, -7.5753e-24),
    15: (0.0, -1.7708e-06, 1.5462e-09, -1.1338e-12, 4.6664e-16, -9.7894e-20, 9.2391e-24),
}  # fmt: skip


def rows(d2, d14, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (151.4728, 20.0, 1.49354),  # 1
        (-1697.8961, d2, None),
        (169.4013, 16.0, 1.49354),
        (87.2097, 9.22, None),
        (1513.0971, 5.89, 1.76866),  # 5
        (124.2907, 0.055, None),
        (124.593, 31.1, 1.59142),
        (-251.5435, 0.2, None),
        (91.3454, 33.37, 1.59142),
        (-434.5025, 5.3, None),  # 10
        (-6175.938, 13.43, 1.49354),
        (655.8596, 39.76, None),
        (-152.2659, 8.0, 1.49354),
        (-25432.3389, d14, None),
        (-104.6496, 4.0, 1.49354),  # 15
        (-88.0, 7.48, 1.432),
        (INF, 10.3, 1.539),
        (INF, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5936776A/table-1")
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
