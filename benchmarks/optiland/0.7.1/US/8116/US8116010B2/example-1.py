"""Projection lens with variable focal length, 7 elements, 1 to 1.1 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.05  # no value depends on it

POSITIONS = {  # d4, d8, d16
    1: (0.93, 0.103, 0.0004178997),
    2: (0.819, 0.174, -0.0009967083),
    3: (0.752, 0.221, -0.00180487),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    1: (-90.88597, -0.19844, 1.6695, -2.03244, 0.788764, 0.0820585, 1.2571, -0.957031, 0.769363, -5.15647, 3.24531, 14.5512, -38.8462, 45.0215, -19.978),
    2: (-91.0, -0.148683, 1.24236, 0.615708, -6.08819, 6.43267, 4.01466, -2.82505, -7.4415, 5.22005, -31.7946, 34.9642, -16.9255, 141.498, -150.036),
    7: (0.0, 0.0, -0.110652, 0.0, -0.886733, 0.0, 3.19345, 0.0, -14.3777, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    8: (0.0, 0.0, 0.0128963, 0.0, -0.592912, 0.0, 1.20064, 0.0, -7.41409, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d8, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (-8.106, 0.209, 1.491),  # 1
        (30.76, 0.278, None),
        (-2.202, 0.063, 1.4875),
        (0.888, d4, None),
        (2.572, 0.156, 1.7725),  # 5
        (-3.37, 1.283, None),
        (4.54, 0.288, 1.5686),
        (-1.185, d8, None),
        (-1.236, 0.06, 1.7283),
        (1.775, 0.096, None),  # 10
        (-7.455, 0.314, 1.4875),
        (-1.394, 0.128, None),
        (2.743, 0.384, 1.5891),
        (-1.663, 0.754, None),
        (INF, 1.271, 1.5163),  # 15
        (INF, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8116010B2/example-1")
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
