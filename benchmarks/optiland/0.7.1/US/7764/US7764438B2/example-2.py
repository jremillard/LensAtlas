"""Zoom lens, 8 elements, 6.61 to 31.75 mm, f/3.44 to 5.17. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.33  # no value depends on it

POSITIONS = {  # d3, d7, d14, d16
    1: (0.527, 11.42, 5.432, 1.299),
    2: (3.535, 7.213, 6.126, 2.553),
    3: (7.604, 4.102, 6.915, 3.581),
    4: (10.327, 2.096, 7.896, 3.855),
    5: (11.47, 0.9, 12.236, 2.495),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 3.43788e-05, 4.33169e-08, -3.14573e-09, 3.63435e-11),
    4: (0.0, -3.7482e-05, 1.64482e-05, -5.4184e-07, 6.88617e-09),
    5: (-0.192, -0.000330754, 2.71844e-05, -1.30015e-06, 3.47164e-08),
    9: (0.281, -0.000627098, 6.31717e-05, -7.08095e-06, 1.82784e-06),
    10: (0.0, 0.00168212, 0.000168169, -2.07636e-05, 4.64627e-06),
    15: (1.426, 3.60839e-05, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d7, d14, d16):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (21.131, 0.8, 1.84666),  # 1
        (16.243, 3.25, 1.497),
        (-31.28, d3, None),
        (-20.143, 0.8, 1.8061),
        (5.121, 1.027, None),  # 5
        (6.603, 1.762, 1.92286),
        (11.07, d7, None),
        (INF, 0.1, None),
        (4.877, 1.91, 1.56384),
        (-28.445, 0.1, None),  # 10
        (10.231, 1.66, 1.883),
        (-7.561, 0.7, 1.69895),
        (3.556, 0.8, None),
        (INF, d14, None),
        (11.784, 2.4, 1.51633),  # 15
        (-39.468, d16, None),
        (INF, 0.5, 1.54771),
        (INF, 0.5, None),
        (INF, 0.5, 1.51633),
        (INF, 0.59, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7764438B2/example-2")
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
out["bf_5"] = focus(lens)
print(json.dumps(out))
