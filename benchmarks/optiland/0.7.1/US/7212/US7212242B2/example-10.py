"""Zoom lens, 4 elements, 4.38 to 12.7 mm, f/2.84 to 4.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.22  # no value depends on it

POSITIONS = {  # d4, d9
    1: (19.85, 6.61),
    2: (8.42, 9.22),
    3: (1.91, 13.52),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.000959521, -1.72098e-05, 1.13583e-07),
    2: (0.0, -0.000360488, 3.77368e-05, -1.07135e-06),
    3: (0.0, -0.00101828, 1.27783e-05, 1.61699e-07),
    4: (0.0, -0.00056777, 1.51253e-06, 1.26398e-07),
    6: (0.0, -0.000801515, -2.76063e-05, -3.86277e-06),
    7: (0.0, 0.00905298, -0.00186656, 0.000148924),
    8: (0.0, 0.00967002, -0.00117161, 7.64468e-05),
    9: (0.0, 0.00785242, 0.000115922, 3.78215e-05),
}  # fmt: skip


def rows(d4, d9):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (-31.474, 1.2, 1.883),  # 1
        (6.197, 2.48, None),
        (10.479, 2.2, 1.84666),
        (47.491, d4, None),
        (INF, 0.8, None),  # 5
        (3.789, 3.61, 1.497),
        (-16.623, 0.0, None),
        (-39.726, 0.8, 1.84666),
        (14.332, d9, None),
        (INF, 1.44, 1.54771),  # 10
        (INF, 0.8, None),
        (INF, 0.8, 1.51633),
        (INF, 1.0, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7212242B2/example-10")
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
