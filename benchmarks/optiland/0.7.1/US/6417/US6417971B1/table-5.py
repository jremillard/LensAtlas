"""Zoom projection lens for a digital chip, 322.41 to 634.64 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 23
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d5, d11, d19, d23
    1: (16047.0, 42.651, 193.998, 40.683, 490.0),
    2: (24147.0, 104.114, 86.943, 86.275, 490.003),
    3: (32148.0, 99.122, 12.0, 166.21, 490.011),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    4: (0.0, -1.1309e-08, -2.1131e-13, -7.7869e-17, 1.0282e-20, -8.63e-25, 2.3371e-29),
    6: (0.0, 3.2299e-08, 9.2468e-13, 2.3854e-16, 2.9361e-20, -3.8454e-24, 9.6267e-28),
    8: (0.0, 2.8793e-09, -1.1965e-11, 9.0379e-17, -1.6077e-19, -9.5758e-23, 1.7893e-26),
    9: (0.0, 3.7715e-08, -5.1432e-12, -2.647e-16, 6.8702e-21, -2.0528e-23, 7.7139e-27),
    21: (0.0, 1.3255e-08, 3.4416e-12, -8.6612e-16, 1.071e-19, -5.6243e-24, 8.4682e-29),
}  # fmt: skip


def rows(d5, d11, d19, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (INF, 6.09264, None),  # 1
        (469.1296, 12.0, 1.62004),
        (176.4976, 0.5, None),
        (152.1949, 42.83528, 1.49176),
        (-1177.083, d5, None),  # 5
        (881.8484, 15.0, 1.49176),
        (112.3877, 32.37052, None),
        (-176.4906, 14.0, 1.49176),
        (-34734.4229, 1.0, None),
        (234.1772, 13.0, 1.76182),  # 10
        (867.4759, d11, None),
        (141.065, 23.0, 1.48749),
        (-467.6623, 0.5, None),
        (161.7719, 14.0, 1.6935),
        (500.3741, 10.45864, None),  # 15
        (-465.6965, 7.0, 1.62004),
        (113.047, 11.91093, None),
        (716.9085, 15.0, 1.48749),
        (-261.1313, d19, None),
        (-131.985, 16.0, 1.49176),  # 20
        (-135.9592, 1.0, None),
        (INF, -150.0, None),
        (INF, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6417971B1/table-5")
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
