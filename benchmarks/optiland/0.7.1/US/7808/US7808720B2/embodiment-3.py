"""Zoom lens, 6 elements, 6.36 to 18.6 mm, f/2.8 to 5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.32  # no value depends on it

POSITIONS = {  # d4, d10, d12, d16
    1: (11.84, 3.93, 2.92, 0.304316),
    2: (5.71, 9.11, 1.94, 0.309658),
    3: (1.1, 16.1, 1.5, 0.297025),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -0.00010045, -2.4056e-05, 1.4601e-06, -4.4492e-08),
    4: (0.0, -0.00044351, -1.6507e-05, 9.1367e-07, -3.5404e-08),
    6: (-1.0, 0.00013059, 7.0136e-06, 1.6071e-06, 0.0),
    7: (0.0, 0.00052414, 1.0338e-05, 1.0924e-06, 0.0),
    11: (0.0, 8.8153e-05, 8.6423e-06, 8.3515e-07, 5.599e-09),
    12: (0.0, 0.00032272, -8.708e-06, 1.6425e-06, 0.0),
}  # fmt: skip


def rows(d4, d10, d12, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (148.181, 0.7, 1.7725),  # 1
        (6.763, 1.4, None),
        (11.321, 1.6, 1.60641),
        (49.534, d4, None),
        (INF, 0.6, None),  # 5
        (5.264, 1.4, 1.76802),
        (-27.91, 0.1, None),
        (16.818, 1.5, 1.8061),
        (-6.061, 0.9, 1.71736),
        (3.304, d10, None),  # 10
        (19.838, 1.9, 1.54358),
        (-13.242, d12, None),
        (INF, 0.5, 1.51633),
        (INF, 0.5, None),
        (INF, 0.5, 1.51633),  # 15
        (INF, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7808720B2/embodiment-3")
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
