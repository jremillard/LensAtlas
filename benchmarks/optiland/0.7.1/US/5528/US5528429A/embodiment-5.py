"""Zoom lens, 8 elements, 39.1 to 116.4 mm, f/3.62 to 10.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d13, d17
    1: (1.5, 10.886, 8.000277),
    2: (5.212, 7.174, 18.21979),
    3: (10.311, 2.074, 57.53619),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    3: (0.0, 0.0, 1.8053e-06, 0.0, 3.7365e-07, 0.0, -1.2463e-08, 0.0, 1.8326e-10, 0.0, -9.6454e-13, 0.0, 0.0, 0.0, 0.0),
    10: (0.0, 0.0, -3.8629e-05, 0.0, -6.5195e-07, 0.0, 9.8473e-09, 0.0, -6.2355e-12, 0.0, -1.4515e-13, 0.0, 0.0, 0.0, 0.0),
    14: (0.0, -0.00049848, 0.00024903, -4.1162e-05, 4.4818e-06, 8.1797e-08, -5.1475e-08, -4.2511e-10, 3.517e-10, 7.9128e-12, -1.8239e-12, 6.0303e-16, 6.4064e-16, 1.0109e-16, 1.1619e-17),
    15: (0.0, -0.00049448, 0.0001331, -1.2134e-05, -7.4522e-07, 3.9796e-08, 3.1759e-08, -6.6232e-09, 1.9651e-10, 3.0611e-11, -1.6945e-12, -1.5678e-15, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d13, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (-19.626, 1.5, 1.8075),  # 1
        (-32.104, 1.0, None),
        (143.565, 2.0, 1.5168),
        (-29.168, d4, None),
        (28.367, 4.247, 1.54072),  # 5
        (253.548, 0.845, None),
        (-69.892, 3.168, 1.805),
        (121.833, 2.5, None),
        (INF, 2.6, None),
        (-135.135, 2.173, 1.584),  # 10
        (-82.95, 3.027, None),
        (67.09, 4.932, 1.4931),
        (-19.492, d13, None),
        (-35.497, 2.335, 1.5834),
        (-23.461, 3.211, None),  # 15
        (-12.629, 1.0, 1.7725),
        (829.579, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5528429A/embodiment-5")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
