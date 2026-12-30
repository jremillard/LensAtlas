"""Viewfinder, 4 elements, 51.33 to 50.07 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d9
    1: (2.38, 2.32),
    2: (0.7, 4.0),
    3: (4.1, 0.6),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (6.96037, -8.33537e-07, -2.76983e-07, 3.16395e-09, -9.94943e-12),
    8: (3.32658, -2.96857e-05, -4.47945e-07, 4.50476e-09, -1.61645e-11),
    10: (1.13589, -1.20274e-05, 1.43817e-07, -2.31785e-09, 2.35917e-12),
}  # fmt: skip


def rows(d7, d9):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (INF, 0.6, None),  # 1
        (INF, 1.0, 1.58306),
        (INF, 3.3, None),
        (INF, 81.44, 1.51633),
        (INF, 0.5, None),  # 5
        (-784.851, 1.75, 1.78472),
        (64.053, d7, None),
        (29.156, 5.0, 1.5247),
        (-33.821, d9, None),
        (19.48, 5.45, 1.5247),  # 10
        (-403.07, 2.59, None),
        (-39.534, 2.0, 1.49171),
        (15.023, 22.0, None),
        (INF, 0.0, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8014074B2/example-7")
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
