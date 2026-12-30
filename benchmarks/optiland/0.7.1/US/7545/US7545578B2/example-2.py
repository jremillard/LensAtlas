"""Zoom projection lens, 12 elements, 16.69 to 24.72 mm, f/1.95 to 2.59. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.84  # no value depends on it

POSITIONS = {  # d8, d10, d13, d16, d21, d26
    1: (15.44, 42.73, 4.16, 2.58, 4.75, 10.14536),
    2: (0.7, 27.78, 14.14, 5.17, 21.86, 10.13874),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-0.8653, 3.884e-05, -1.914e-07, 8.984e-10, -2.099e-12, 1.873e-15),
    4: (-4.329, 5.972e-05, -3.24e-07, 1.302e-09, -3.213e-12, 1.805e-15),
}  # fmt: skip


def rows(d8, d10, d13, d16, d21, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (38.97, 1.9, 1.7495),  # 1
        (18.25, 6.25, None),
        (60.0, 2.8, 1.52996),
        (24.63, 9.96, None),
        (-24.76, 1.5, 1.60311),  # 5
        (181.14, 3.83, None),
        (1035.79, 6.27, 1.60342),
        (-33.35, d8, None),
        (102.51, 3.12, 1.834),
        (-247.75, d10, None),  # 10
        (38.6, 4.03, 1.5168),
        (-558.66, 12.1, None),
        (INF, d13, None),
        (280.34, 1.0, 1.834),
        (19.9, 5.33, 1.48749),  # 15
        (-40.04, d16, None),
        (-20.14, 1.1, 1.834),
        (49.06, 5.4, 1.48749),
        (-28.35, 0.2, None),
        (93.19, 7.68, 1.48749),  # 20
        (-25.56, d21, None),
        (176.6, 2.87, 1.80518),
        (-105.66, 1.0, None),
        (INF, 28.0, 1.51633),
        (INF, 18.0, 1.80518),  # 25
        (INF, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7545578B2/example-2")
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
