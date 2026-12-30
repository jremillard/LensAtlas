"""Zoom lens, 9 elements, 6.62 to 31.74 mm, f/3.31 to 5.16. Optiland 0.7.1.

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

POSITIONS = {  # d2, d7, d11, d14, d16
    1: (0.57, 11.18, 0.38, 3.34, 4.54),
    2: (5.03, 6.03, 2.69, 7.88, 3.23),
    3: (9.28, 0.43, 0.22, 13.49, 2.28),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -2.41125e-05, -3.21539e-07, 0.0, 0.0),
    2: (0.0, -6.80953e-06, -3.70482e-08, 0.0, 0.0),
    3: (0.0, 0.00035064, -4.49378e-06, 1.59282e-07, -2.37981e-09),
    4: (-1.061, 0.000344906, 1.17809e-05, -2.5821e-07, 2.30813e-08),
    9: (0.748, -6.22558e-05, 2.61058e-07, 2.30167e-07, -1.23545e-07),
    12: (-0.044, -0.00014265, 1.82011e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d2, d7, d11, d14, d16):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (13.131, 3.17, 1.497),  # 1
        (-145.288, d2, None),
        (-37.836, 0.8, 1.8061),
        (9.35, 2.19, None),
        (-8.965, 0.7, 1.58913),  # 5
        (29.209, 1.48, 1.92286),
        (-28.126, d7, None),
        (INF, 0.37, None),
        (17.925, 1.59, 1.77377),
        (-6.8, 0.61, 1.78472),  # 10
        (-19.935, d11, None),
        (4.41, 1.97, 1.76802),
        (11.157, 0.51, 2.00069),
        (3.55, d14, None),
        (41.001, 2.35, 1.80518),  # 15
        (-14.105, d16, None),
        (INF, 0.5, 1.54771),
        (INF, 0.5, None),
        (INF, 0.5, 1.51633),
        (INF, 0.6, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7450314B2/example-1")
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
