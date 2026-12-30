"""Projection zoom lens, 9 elements, 0.9956 to 1.0952 mm, f/1.7 to 1.78. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d4, d9, d16, d21
    1: (1.3528, 0.3729, 0.0386, 0.002566806),
    2: (1.2129, 0.3926, 0.1588, 0.002256932),
    3: (1.082, 0.4242, 0.2581, 0.002029588),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    1: (0.0, 0.1082237, 0.1758484, 0.002101824, -0.06714115, -0.03023992, 0.02847831, 0.01791367, -0.009394978),
    2: (0.0, 0.1185776, 0.1447293, 0.05545868, -0.02244391, -0.02763185, -0.02720823, -0.008329509, 0.03995375),
}  # fmt: skip


def rows(d4, d9, d16, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (-3.525, 0.2321, 1.491),  # 1
        (-192.489, 0.2732, None),
        (14.109, 0.0928, 1.51633),
        (1.407, d4, None),
        (6.154, 0.1749, 1.80518),  # 5
        (471.932, 1.0556, None),
        (INF, 0.3095, None),
        (1.507, 0.2789, 1.63854),
        (-21.173, d9, None),
        (1.58, 0.077, 1.51633),  # 10
        (0.926, 0.6387, None),
        (-0.82, 0.1006, 1.80518),
        (3.855, 0.379, 1.60311),
        (-1.178, 0.0155, None),
        (7.639, 0.2926, 1.67003),  # 15
        (-2.125, d16, None),
        (2.807, 0.2406, 1.67003),
        (-11.988, 0.5957, None),
        (INF, 1.5241, 1.51633),
        (INF, 0.147, 1.45846),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8503098B2/example-1")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
