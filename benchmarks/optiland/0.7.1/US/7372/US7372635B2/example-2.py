"""Zoom lens, 9 elements, 6.81 to 19.654 mm, f/3.5 to 5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.34  # no value depends on it

POSITIONS = {  # d6, d11, d12, d17, d19
    1: (0.6, 5.62, 7.5, 2.5, 3.6),
    2: (3.35, 2.87, 4.85, 5.24, 3.51),
    3: (5.19, 1.03, 1.03, 9.6, 2.97),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -9.52388e-05, 5.55144e-06, -3.08535e-07, 5.48257e-09),
    6: (0.0, 3.22716e-05, 4.78631e-06, -2.53119e-07, 4.52425e-09),
    13: (0.0, -4.91485e-05, -7.61719e-06, 1.21791e-06, -4.15023e-08),
    14: (0.0, 0.00040596, 5.8535e-07, 8.56264e-07, -3.18996e-08),
    18: (0.0, 0.000629854, -3.03281e-05, 4.96221e-07, -5.27261e-08),
    19: (0.0, 0.000531709, -1.74744e-06, -1.63257e-06, 0.0),
}  # fmt: skip


def rows(d6, d11, d12, d17, d19):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (92.883, 0.8, 1.92286),  # 1
        (9.863, 1.75, None),
        (INF, 7.4, 1.801),
        (INF, 0.16, None),
        (14.947, 2.67, 1.77933),  # 5
        (-14.846, d6, None),
        (-39.26, 0.8, 1.883),
        (17.909, 0.73, None),
        (-18.959, 0.7, 1.87765),
        (11.087, 1.7, 1.92286),  # 10
        (-122.735, d11, None),
        (INF, d12, None),
        (7.9, 3.68, 1.589),
        (-18.676, 0.15, None),
        (8.53, 4.35, 1.497),  # 15
        (-27.187, 0.73, 1.84666),
        (4.74, d17, None),
        (16.474, 2.3, 1.497),
        (-13.74, d19, None),
        (INF, 0.88, 1.54771),  # 20
        (INF, 0.89, None),
        (INF, 0.5, 1.51633),
        (INF, 0.6, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7372635B2/example-2")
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
