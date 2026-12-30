"""Wide-angle lens, 12 elements, 20.1396 mm, f/1.85813. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16
EPD = 0.95  # no value depends on it

POSITIONS = {  # object distance, d11, d15, d16, d20
    1: (INF, 6.6882, 4.1566, 7.3258, 3.5287),
    2: (86.0518, 3.2619, 7.5829, 5.5189, 5.3356),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (-1.0, 8.15384e-06, -6.41018e-09, 3.11521e-11, -7.69764e-14, 6.7523e-17),
    17: (-1.0, -3.75535e-05, 4.12683e-08, 9.7735e-10, -1.51945e-11, 2.4817e-14),
    18: (0.0, 7.81937e-06, 1.19209e-07, 1.46234e-09, -1.69623e-11, 5.0939e-14),
    21: (0.5918, 0.000117009, -7.89642e-07, 5.72645e-09, -2.68019e-11, 5.5035e-14),
    23: (0.0, -7.49387e-05, 4.05516e-07, -2.44584e-09, 8.81114e-12, -1.4105e-14),
}  # fmt: skip


def rows(d11, d15, d16, d20):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (85.0, 2.7, 1.744),  # 1
        (25.0533, 9.4392, None),
        (54.7416, 2.0, 1.58887),
        (18.4256, 10.7082, None),
        (516.864, 3.7787, 1.903658),  # 5
        (-114.1419, 3.537, None),
        (-50.2377, 2.0, 1.62004),
        (30.6947, 10.4006, 1.8515),
        (-261.5465, 0.2, None),
        (41.0143, 5.7649, 1.8515),  # 10
        (-317.4121, d11, None),
        (INF, 0.0, None),
        (56.6941, 4.155, 1.49782),
        (-64.4398, 1.2, 1.80809),
        (364.1222, d15, None),  # 15
        (INF, d16, None),
        (-38.5516, 1.4869, 1.860999),
        (-43.3477, 1.393, None),
        (54.9022, 6.5932, 1.49782),
        (-18.1086, d20, None),  # 20
        (-26.4619, 1.4, 1.68948),
        (48.9165, 2.3305, None),
        (39.3225, 3.4184, 1.832199),
        (INF, 17.1751, None),
        (INF, 1.6, 1.5168),  # 25
        (INF, 0.9931, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12298593B2/example-1")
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
lens = build(table, distance=distance)
out["m"] = magnification(lens)
print(json.dumps(out))
