"""Zoom lens, 11 elements, 5.07 to 17.4 mm, f/3.6 to 5.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.25  # no value depends on it

POSITIONS = {  # d6, d11, d14, d17
    1: (0.6, 10.69, 6.15, 1.51),
    2: (6.76, 4.53, 4.3, 3.36),
    3: (10.79, 0.5, 2.05, 5.61),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -9.87397e-05, 1.15328e-06, -5.49135e-08, 6.09563e-10),
    6: (0.0, -4.24242e-05, 1.40352e-06, -6.5042e-08, 8.57412e-10),
    12: (0.0, -0.000472028, -8.04768e-05, 1.12791e-05, -7.31468e-07),
    13: (0.0, -0.000351794, -6.56639e-05, 9.41874e-06, -6.46097e-07),
    15: (0.0, -0.000387575, -1.62934e-05, 2.60691e-06, -1.30886e-07),
}  # fmt: skip


def rows(d6, d11, d14, d17):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (94.193, 0.8, 2.00069),  # 1
        (10.777, 1.9, None),
        (INF, 8.4, 2.0033),
        (INF, 0.3, None),
        (15.253, 2.67, 1.76802),  # 5
        (-22.635, d6, None),
        (30.598, 0.5, 1.883),
        (7.008, 1.08, None),
        (-14.944, 0.45, 1.883),
        (7.893, 1.12, 1.92286),  # 10
        (162.059, d11, None),
        (9.6, 1.54, 1.62299),
        (-37.829, 1.0, None),
        (INF, d14, None),
        (8.474, 2.66, 1.62299),  # 15
        (-6.619, 0.54, 1.92286),
        (-11.728, d17, None),
        (-29.689, 0.5, 2.0033),
        (4.379, 2.19, 1.51633),
        (10.038, 0.97, None),  # 20
        (12.327, 1.8, 1.84666),
        (-68.566, 4.01, None),
        (INF, 0.5, 1.5168),
        (INF, 0.5, None),
        (INF, 0.5, 1.5168),  # 25
        (INF, 0.37, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7684122B2/example-3")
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
