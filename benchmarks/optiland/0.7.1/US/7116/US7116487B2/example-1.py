"""Zoom lens, 14 elements, 14.871 to 74.184 mm, f/3.5 to 4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.74  # no value depends on it

POSITIONS = {  # d5, d12, d18, d21, d25
    1: (1.0, 11.15, 11.13, 4.1, 1.0),
    2: (10.96, 3.93, 8.95, 8.92, 12.55),
    3: (28.03, 1.0, 8.58, 11.19, 14.96),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 7.3444e-06, -5.476e-08, 4.46078e-10, -1.3804e-12),
    16: (0.0, -3.25911e-05, -2.24817e-09, -1.97658e-09, 9.986e-12),
    21: (0.0, 6.3532e-05, -3.26695e-08, 3.48949e-10, 5.7363e-13),
    25: (0.0, -1.3379e-06, -6.81344e-08, 5.84722e-10, -2.06452e-12),
}  # fmt: skip


def rows(d5, d12, d18, d21, d25):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (78.67, 1.5, 1.80518),  # 1
        (44.526, 8.7, 1.497),
        (3874659.084, 0.2, None),
        (38.299, 5.5, 1.62299),
        (149.092, d5, None),  # 5
        (47.513, 1.2, 1.7725),
        (10.705, 5.9, None),
        (-37.283, 1.05, 1.7725),
        (11.991, 3.5, 1.84666),
        (-159.526, 1.7, None),  # 10
        (-14.017, 1.2, 1.7725),
        (-38.158, d12, None),
        (INF, 0.65, None),
        (17.453, 3.5, 1.497),
        (-35.38, 0.2, None),  # 15
        (19.943, 3.2, 1.497),
        (-19.595, 1.0, 1.801),
        (-170.727, d18, None),
        (15.606, 5.5, 1.497),
        (-20.01, 1.0, 1.7725),  # 20
        (-3292.381, d21, None),
        (-11.529, 1.5, 1.54814),
        (-35.763, 5.58, None),
        (31.596, 3.5, 1.6393),
        (-1207.064, d25, None),  # 25
        (INF, 2.46, 1.54771),
        (INF, 1.0, 1.51633),
        (INF, 0.5, None),
        (INF, 0.7, 1.51633),
        (INF, 0.99, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7116487B2/example-1")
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
