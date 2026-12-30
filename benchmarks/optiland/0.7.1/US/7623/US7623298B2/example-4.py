"""Zoom lens, 13 elements, 5.2 to 35 mm, f/3.72 to 5.14. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 18
EPD = 0.26  # no value depends on it

POSITIONS = {  # d8, d13, d20, d23, d26, d28
    1: (17.8647, 0.5, 5.8449, 1.0, 15.5014, 0.799964),
    2: (7.3474, 1.3217, 0.5, 2.3403, 29.1941, 0.799973),
    3: (0.5, 17.636, 0.5, 21.4999, 0.5663, 0.800012),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.000295, -2.01e-06, 1.07e-08, -2.65e-11),
    2: (0.0, 0.000288, -2.25e-07, 1.29e-08, 2.44e-11),
    9: (0.0, -5.21e-05, 1.19e-08, -2.59e-10, 1.03e-12),
    20: (0.0, -0.000433, -5.36e-06, 1.16e-06, -7.8e-08),
    21: (0.0, -0.000287, 7.1e-07, 1.49e-07, -2.46e-09),
    24: (0.0, 0.000133, 1.36e-06, -3.54e-08, 2.56e-10),
}  # fmt: skip


def rows(d8, d13, d20, d23, d26, d28):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (-8856.997, 1.0, 1.864),  # 1
        (12.948, 5.3, None),
        (INF, 6.6, 1.92286),
        (INF, 6.6, 1.92286),
        (INF, 0.1, None),  # 5
        (44.558, 1.0, 1.834),
        (13.687, 1.88, 1.80518),
        (22.701, d8, None),
        (18.333, 2.85, 1.8061),
        (-84.847, 0.1, None),  # 10
        (38.401, 1.0, 1.84666),
        (18.002, 4.43, 1.497),
        (-16.661, d13, None),
        (-13.135, 1.0, 1.8061),
        (20.059, 0.1, None),  # 15
        (12.944, 1.53, 1.80809),
        (-24.619, 0.5, None),
        (INF, 0.5, None),
        (-45.768, 1.0, 1.7432),
        (7.508, d20, None),  # 20
        (13.038, 3.17, 1.497),
        (-7.0, 1.0, 1.80518),
        (-10.526, d23, None),
        (47.772, 3.05, 1.48749),
        (-7.939, 1.0, 1.7495),  # 25
        (-16.987, d26, None),
        (INF, 0.8, 1.5),
        (INF, d28, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7623298B2/example-4")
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
