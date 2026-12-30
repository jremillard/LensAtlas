"""Focusable projection lens for large screens, cathode ray tube, 133-136 mm, F/1.14-1.21, table 2. Optiland 0.7.1.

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
    1: (2011.04, 8.666, 15.152, 0.007),
    2: (3216.36, 7.538, 12.082, 0.007),
    3: (7977.86, 6.295, 9.157, 0.006),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -1.2383e-07, -7.3566e-11, -1.1297e-15, -1.2815e-18, -6.0722e-23, 6.8198e-26),
    2: (0.0, -4.34e-09, -9.1021e-11, 1.4173e-15, 1.1015e-18, -1.8614e-22, 3.1598e-26),
    3: (0.0, -1.2598e-06, 1.1729e-10, -8.9211e-15, 8.1323e-19, 8.7118e-23, -6.6213e-26),
    4: (0.0, -1.7888e-06, 1.6828e-10, -2.4113e-15, -6.7715e-18, 1.2061e-21, -8.2044e-26),
    11: (0.0, 4.3378e-07, -2.2939e-10, 2.5757e-14, -2.6463e-17, 1.4467e-20, -3.3247e-24),
    12: (0.0, 7.1797e-07, -1.4005e-10, -1.7508e-13, 1.3575e-16, -6.5255e-20, 9.3449e-24),
    13: (0.0, -2.764e-06, -6.0873e-10, 4.902e-13, -1.8613e-16, -1.4151e-19, 7.1512e-23),
    14: (0.0, -2.488e-06, -1.3751e-10, 4.4652e-13, -3.7105e-16, 1.2365e-19, -1.0036e-23),
    15: (0.0, -1.7708e-06, 1.5462e-09, -1.1338e-12, 4.6664e-16, -9.7894e-20, 9.2391e-24),
}  # fmt: skip


def rows(d2, d14, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (151.2999, 20.0, 1.49354),  # 1
        (-1470.8759, d2, None),
        (176.0888, 16.0, 1.49354),
        (88.204, 8.0, None),
        (1513.0971, 5.89, 1.76866),  # 5
        (124.2907, 0.055, None),
        (124.61, 31.1, 1.59142),
        (-251.5435, 0.2, None),
        (91.3454, 33.37, 1.59142),
        (-434.5025, 8.79, None),  # 10
        (1284.702, 8.8, 1.49354),
        (387.3041, 38.72, None),
        (-144.7297, 10.1, 1.49354),
        (-3604.0411, d14, None),
        (-104.6496, 4.0, 1.49354),  # 15
        (-88.0, 7.48, 1.432),
        (INF, 10.3, 1.539),
        (INF, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5936776A/table-2")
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
