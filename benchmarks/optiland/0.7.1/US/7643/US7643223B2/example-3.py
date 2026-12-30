"""Folded zoom lens for flat cameras, 5.08 to 17.73 mm, example 3. Optiland 0.7.1.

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

POSITIONS = {  # d6, d11, d14, d19, d21
    1: (0.6, 7.94, 8.95, 2.84, 2.56),
    2: (4.28, 4.29, 4.86, 7.5, 1.96),
    3: (8.06, 0.5, 1.05, 10.49, 2.77),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -7.96935e-07, -5.02527e-06, 2.31046e-07, -4.67786e-09),
    6: (0.0, 8.56548e-05, -3.14941e-06, 1.50538e-07, -3.40658e-09),
    7: (0.0, -3.56844e-06, 9.98511e-07, -1.60774e-07, 0.0),
    12: (0.0, 0.00159568, 4.25525e-05, 1.09265e-05, 0.0),
    13: (0.0, 0.00214185, 6.47142e-05, 1.62205e-05, 0.0),
    15: (0.0, 0.000715811, 2.38332e-05, 8.38892e-07, 4.82105e-08),
    16: (0.0, 0.0012287, 3.94324e-05, -2.46195e-07, 2.99993e-07),
}  # fmt: skip


def rows(d6, d11, d14, d19, d21):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (110.793, 0.8, 2.00069),  # 1
        (10.296, 2.35, None),
        (INF, 8.4, 1.90366),
        (INF, 0.16, None),
        (19.319, 2.8, 1.76802),  # 5
        (-14.066, d6, None),
        (-63.073, 0.71, 1.883),
        (16.117, 0.96, None),
        (-13.958, 1.62, 1.92286),
        (-6.291, 0.7, 1.883),  # 10
        (-1134.962, d11, None),
        (7.264, 1.14, 1.55087),
        (23.042, 0.63, None),
        (INF, d14, None),
        (7.912, 2.38, 1.55087),  # 15
        (46.701, 0.15, None),
        (7.3, 2.96, 1.883),
        (-11.443, 0.66, 2.00069),
        (4.915, d19, None),
        (9.243, 2.35, 1.497),  # 20
        (266.816, d21, None),
        (INF, 0.5, 1.54771),
        (INF, 0.5, None),
        (INF, 0.5, 1.51633),
        (INF, 0.37, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7643223B2/example-3")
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
