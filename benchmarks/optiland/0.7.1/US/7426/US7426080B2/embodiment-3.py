"""Zoom projection lens, 14 elements, 19.42 to 27.18 mm, f/1.75 to 2.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.97  # no value depends on it

POSITIONS = {  # d8, d14, d16, d24, d28
    1: (17.9, 25.01, 2.99, 0.6, 11.79569),
    2: (2.21, 9.43, 19.36, 15.5, 11.79856),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 1.641e-05, -3.528e-08, 1.022e-10, -1.518e-13, 1.294e-16),
    4: (0.0, 1.01e-05, -4.988e-08, 1.667e-10, -3.81e-13, 5.116e-16),
    21: (0.0, -1.678e-05, -5.448e-08, 5.14e-10, -2.627e-12, 5.195e-15),
    22: (0.0, -9.868e-06, -2.984e-08, 2.018e-10, -7.819e-13, 1.176e-15),
}  # fmt: skip


def rows(d8, d14, d16, d24, d28):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (57.28, 2.8, 1.60311),  # 1
        (26.32, 6.86, None),
        (85.88, 4.0, 1.52996),
        (26.0, 15.17, None),
        (-31.67, 2.0, 1.60311),  # 5
        (95.56, 1.47, None),
        (302.88, 4.91, 1.834),
        (-65.49, d8, None),
        (-511.25, 2.0, 1.80518),
        (41.91, 8.86, 1.7495),  # 10
        (-94.53, 0.15, None),
        (41.62, 5.53, 1.7725),
        (553.88, 10.0, None),
        (INF, d14, None),
        (65.36, 1.96, 1.48749),  # 15
        (-11844.44, d16, None),
        (-30.32, 2.84, 1.60311),
        (-16.87, 1.2, 1.834),
        (31.24, 5.49, 1.48749),
        (-38.72, 2.78, None),  # 20
        (-80.94, 3.5, 1.52996),
        (-68.0, 0.5, None),
        (329.52, 7.96, 1.60311),
        (-29.63, d24, None),
        (81.12, 5.05, 1.48749),  # 25
        (-112.06, 2.0, None),
        (INF, 31.34, 1.51633),
        (INF, d28, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7426080B2/embodiment-3")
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
print(json.dumps(out))
