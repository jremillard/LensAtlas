"""Zoom lens, 9 elements, 4.6026 to 13.1995 mm, f/2.852 to 4.8074. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.23  # no value depends on it

POSITIONS = {  # d4, d8, d9, d14, d16, d20
    1: (0.99533, 5.55453, 6.4631, 1.14964, 2.40112, 0.89976),
    2: (3.39288, 3.15642, 3.5284, 4.34907, 2.13799, 0.89807),
    3: (5.65079, 0.89912, 0.99886, 7.81548, 1.19953, 0.89973),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.0024814, -4.0712e-05, 1.3226e-06),
    3: (0.0, -0.001193, 5.418e-06, 2.5464e-07),
    5: (0.0, -0.0020881, 0.00023414, -5.6282e-06),
    6: (0.0, -0.0034938, 0.0002234, -5.8606e-07),
    10: (0.0, -0.00042747, -1.1457e-05, -3.1682e-07),
    11: (0.0, 0.000393, -1.2046e-05, -2.457e-09),
    17: (0.0, 0.0024873, -0.00017543, 5.7543e-06),
}  # fmt: skip


def rows(d4, d8, d9, d14, d16, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (-5.5389, 6.0, 1.84666),  # 1
        (INF, 0.15, None),
        (7.9429, 2.4, 1.8061),
        (-16.2044, d4, None),
        (-10.475, 0.8, 1.7432),  # 5
        (5.7272, 0.6, None),
        (13.8244, 1.4, 1.84666),
        (-47.0781, d8, None),
        (INF, d9, None),
        (10.0272, 7.3544, 1.6935),  # 10
        (-7.8359, 0.15, None),
        (17.0148, 2.4988, 1.51742),
        (-7.074, 0.7, 1.80518),
        (6.2662, d14, None),
        (8.3747, 2.5, 1.48749),  # 15
        (-18.1774, d16, None),
        (-141.5544, 0.7, 1.58423),
        (INF, 0.7, None),
        (INF, 0.6, 1.54771),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6995922B2/embodiment-7")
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
