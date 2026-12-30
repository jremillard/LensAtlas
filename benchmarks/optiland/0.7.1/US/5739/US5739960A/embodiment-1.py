"""Zoom lens, embodiment 1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.31  # no value depends on it

POSITIONS = {  # d6, d11, d15, d20, d25
    1: (0.32, 6.91, 2.1, 5.2, 2.83),
    2: (11.35, 4.39, 4.19, 3.12, 2.83),
    3: (35.21, 2.31, 5.9, 1.4, 2.83),
}

ASPHERES = {  # surface: K, A4, A5, A6, A7, A8, A9, A10
    1: (0.0, 2.38906e-05, -2.67954e-06, 1.24735e-07, 6.50446e-09, -3.7749e-10, -1.56913e-11, 9.79614e-13),
    20: (0.0, 0.000130197, -7.61226e-06, -2.2072e-07, 4.00208e-07, -3.82378e-08, -2.04102e-09, 2.87962e-10),
}  # fmt: skip


def rows(d6, d11, d15, d20, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (30.093, 1.1, 1.7432),  # 1
        (15.866, 6.05, None),
        (123.092, 1.0, 1.7725),
        (18.627, 2.13, None),
        (21.219, 2.8, 1.84666),  # 5
        (36.029, d6, None),
        (21.472, 0.7, 1.84666),
        (12.223, 2.0, 1.7725),
        (560.166, 0.1, None),
        (17.272, 1.3, 1.804),  # 10
        (75.829, d11, None),
        (INF, 1.3, None),
        (-44.705, 1.5, 1.80518),
        (-6.706, 0.6, 1.72342),
        (16.21, d15, None),  # 15
        (-5.952, 0.6, 1.80518),
        (33.624, 3.5, 1.7725),
        (-8.583, 0.1, None),
        (16.058, 2.8, 1.7432),
        (-38.957, d20, None),  # 20
        (-40.677, 0.8, 1.62004),
        (24.335, 2.9, 1.7725),
        (-25.006, 3.0, None),
        (INF, 4.1, 1.51633),
        (INF, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5739960A/embodiment-1")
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
