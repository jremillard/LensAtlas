"""Zoom projection lens, 14 elements, 19.42 to 32.05 mm, f/1.75 to 2.64. Optiland 0.7.1.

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

POSITIONS = {  # d8, d11, d14, d16, d24, d28
    1: (25.07, 0.7, 24.22, 2.87, 0.6, 11.80834),
    2: (1.33, 0.7, 0.67, 25.53, 25.23, 11.81621),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 1.567e-05, -3.486e-08, 1.005e-10, -1.441e-13, 1.235e-16),
    4: (0.0, 8.84e-06, -5.126e-08, 1.695e-10, -3.432e-13, 4.314e-16),
    21: (0.0, -1.434e-05, -4.971e-08, 5.175e-10, -2.528e-12, 5.126e-15),
    22: (0.0, -8.967e-06, -3.292e-08, 2.392e-10, -9.261e-13, 1.463e-15),
}  # fmt: skip


def rows(d8, d11, d14, d16, d24, d28):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (72.03, 2.8, 1.51633),  # 1
        (26.57, 7.6, None),
        (116.21, 4.0, 1.52996),
        (28.4, 15.47, None),
        (-28.59, 2.0, 1.61272),  # 5
        (210.52, 1.31, None),
        (-706.97, 4.99, 1.834),
        (-49.69, d8, None),
        (283.64, 8.03, 1.7495),
        (-35.36, 2.0, 1.80518),  # 10
        (-137.29, d11, None),
        (44.41, 5.09, 1.6968),
        (680.82, 10.0, None),
        (INF, d14, None),
        (53.89, 2.32, 1.48749),  # 15
        (250.69, d16, None),
        (-41.36, 2.78, 1.60311),
        (-19.12, 1.2, 1.834),
        (25.82, 5.04, 1.48749),
        (-60.72, 3.88, None),  # 20
        (-209.2, 3.5, 1.52996),
        (-128.51, 0.5, None),
        (230.9, 7.57, 1.60311),
        (-31.72, d24, None),
        (116.77, 4.46, 1.61272),  # 25
        (-105.28, 2.0, None),
        (INF, 31.34, 1.51633),
        (INF, d28, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7426080B2/embodiment-1")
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
