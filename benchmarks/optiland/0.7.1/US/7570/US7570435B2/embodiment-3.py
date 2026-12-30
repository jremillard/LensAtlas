"""Zoom lens, 7 elements, 5.57 to 16.7 mm, f/2.94 to 5.56. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.28  # no value depends on it

POSITIONS = {  # d4, d11, d13
    1: (14.38, 2.7, 6.45),
    2: (8.04, 9.14, 4.83),
    3: (2.03, 19.4, 2.6),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-0.6222, 0.0002697, -9.608e-06, -1.996e-07, 4.805e-09, 0.0),
    4: (0.0, -0.0002732, 9.958e-06, -1.37e-07, 0.0, 0.0),
    6: (0.0, -0.0005198, -1.81e-05, 1.721e-06, -1.33e-07, 0.0),
    13: (0.0, 0.0004072, -5.13e-05, 6.943e-06, -4.141e-07, 9.128e-09),
}  # fmt: skip


def rows(d4, d11, d13):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (-84.423, 1.1, 1.514),  # 1
        (5.404, 2.309, None),
        (14.387, 1.6, 1.9),
        (26.719, d4, None),
        (INF, 0.3, None),  # 5
        (4.964, 1.9, 1.805),
        (144.593, 0.5, 1.717),
        (4.496, 0.6, None),
        (43.557, 0.6, 1.62),
        (6.034, 1.2, 1.589),  # 10
        (-10.835, d11, None),
        (-237.873, 1.1, 1.665),
        (-14.202, d13, None),
        (INF, 0.9, 1.517),
        (INF, 0.87, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7570435B2/embodiment-3")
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
