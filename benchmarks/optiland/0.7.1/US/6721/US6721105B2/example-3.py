"""Zoom lens for a digital camera, 12 elements, 9.17034 to 69.0421 mm, f/2.94 to 4.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.46  # no value depends on it

POSITIONS = {  # object distance, d5, d11, d18, d21, d23, d27
    1: (INF, 2.0, 27.01938, 5.66133, 2.39541, 4.42781, 1.6145),
    2: (INF, 19.85258, 11.2975, 1.57321, 14.2561, 4.42781, 1.6109),
    3: (INF, 33.07754, 2.05, 1.21501, 22.68458, 4.42781, 1.607),
    4: (412.745, 2.0, 27.01938, 5.66133, 1.99947, 4.82375, 1.6145),
    5: (402.846, 19.85258, 11.2975, 1.57321, 11.37514, 7.30877, 1.6109),
    6: (390.802, 33.07754, 2.05, 1.21501, 10.3227, 16.78969, 1.607),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    21: (0.0, 2.348e-05, -7.2353e-07, 2.6794e-08, -5.4851e-10),
}  # fmt: skip


def rows(d5, d11, d18, d21, d23, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (113.3025, 1.3, 1.84666),  # 1
        (54.6061, 3.8163, 1.72916),
        (-360.8574, 0.1, None),
        (39.1502, 2.9619, 1.497),
        (109.2867, d5, None),  # 5
        (152.0085, 1.2, 1.804),
        (10.7469, 3.8839, None),
        (-31.5152, 1.0, 1.64),
        (20.2609, 0.9427, None),
        (18.8173, 2.2482, 1.84666),  # 10
        (171.9617, d11, None),
        (INF, 0.5, None),
        (20.7359, 2.8563, 1.497),
        (-34.788, 2.0251, None),
        (12.0905, 5.5, 1.71999),  # 15
        (34.4953, 0.7228, None),
        (-39.2689, 0.9, 1.72151),
        (10.9866, d18, None),
        (17.9774, 0.9, 1.83481),
        (9.234, 5.0457, 1.58313),  # 20
        (-31.1087, d21, None),
        (20.2266, 2.9734, 1.48749),
        (319.8053, d23, None),
        (INF, 2.76, 1.51633),
        (INF, 2.0, None),  # 25
        (INF, 0.5, 1.51633),
        (INF, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6721105B2/example-3")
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
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
distance, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_4"] = magnification(lens)
distance, *spaces = POSITIONS[5]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_5"] = magnification(lens)
distance, *spaces = POSITIONS[6]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_6"] = magnification(lens)
print(json.dumps(out))
