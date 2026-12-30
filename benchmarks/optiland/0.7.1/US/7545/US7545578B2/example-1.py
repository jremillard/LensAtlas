"""Zoom projection lens, 12 elements, 16.69 to 24.72 mm, f/1.95 to 2.53. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.83  # no value depends on it

POSITIONS = {  # d8, d10, d13, d16, d21, d26
    1: (16.67, 40.83, 11.89, 2.57, 5.14, 10.16779),
    2: (0.7, 27.04, 21.39, 5.41, 22.56, 10.17627),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-0.8653, 3.926e-05, -1.694e-07, 6.613e-10, -1.07e-12, 2.387e-16),
    4: (-4.329, 5.292e-05, -2.753e-07, 8.831e-10, -1.443e-12, -1.109e-15),
}  # fmt: skip


def rows(d8, d10, d13, d16, d21, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (39.99, 1.9, 1.7495),  # 1
        (18.24, 6.2, None),
        (60.0, 2.8, 1.52996),
        (26.53, 9.66, None),
        (-25.23, 1.5, 1.60311),  # 5
        (104.21, 4.5, None),
        (527.21, 6.53, 1.60342),
        (-33.28, d8, None),
        (79.82, 3.59, 1.66998),
        (-210.12, d10, None),  # 10
        (36.53, 3.8, 1.5168),
        (7504.65, 4.23, None),
        (INF, d13, None),
        (309.8, 1.0, 1.834),
        (19.13, 5.28, 1.48749),  # 15
        (-38.25, d16, None),
        (-19.33, 1.1, 1.834),
        (47.26, 5.38, 1.48749),
        (-27.62, 0.5, None),
        (97.46, 7.17, 1.48749),  # 20
        (-24.53, d21, None),
        (186.01, 2.76, 1.80518),
        (-100.56, 1.0, None),
        (INF, 28.0, 1.51633),
        (INF, 18.0, 1.80518),  # 25
        (INF, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7545578B2/example-1")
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
