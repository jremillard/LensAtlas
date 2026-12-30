"""Viewfinder, 4 elements, 51.11 to 48.73 mm. Optiland 0.7.1.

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
    1: (2.56, 2.14),
    2: (0.7, 4.0),
    3: (4.19, 0.51),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (6.36602, 8.23819e-07, -1.7775e-07, 6.76616e-10, -1.56161e-12),
    8: (-1.26111, 1.03583e-05, -1.41272e-07, 6.62637e-11, 1.78319e-13),
    10: (0.156975, -2.45955e-05, -4.59917e-08, 2.9186e-10, -2.25989e-12),
    12: (11.6956, 8.1584e-06, -1.21407e-08, 1.10325e-09, -2.98027e-12),
}  # fmt: skip


def rows(d7, d9):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (INF, 0.6, None),  # 1
        (INF, 1.0, 1.58306),
        (INF, 3.3, None),
        (INF, 83.8, 1.65844),
        (INF, 0.69, None),  # 5
        (-278.467, 1.75, 1.58306),
        (48.037, d7, None),
        (28.487, 4.72, 1.5247),
        (-115.198, d9, None),
        (18.138, 5.25, 1.5247),  # 10
        (-43.017, 2.92, None),
        (-58.747, 2.97, 1.49171),
        (13.398, 22.0, None),
        (INF, 0.0, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8014074B2/example-6")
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
