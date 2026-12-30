"""Projection zoom lens, 12 elements, 13 to 15.8 mm, f/2.56 to 3.35. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 20
EPD = 0.65  # no value depends on it

POSITIONS = {  # d9, d13, d15, d20, d27, d29
    1: (1.53, 3.53, 3.65, 0.9, 32.0, 1.161589),
    2: (1.5, 2.08, 2.53, 1.18, 34.32, 1.299379),
    3: (1.58, 1.09, 0.8, 1.41, 36.74, 1.500569),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    3: (0.0, 8.41056e-05, -2.00679e-07, 2.56351e-10, 4.33244e-14, -4.72205e-16, 4.51967e-19, -1.23302e-22),
    4: (0.0, 8.77272e-05, -1.48849e-07, -6.3458e-11, 6.43428e-13, 8.98724e-16, -5.1397e-18, 4.79525e-21),
    26: (0.0, 9.25126e-07, -1.02093e-07, 1.51338e-09, -7.91027e-12, 0.0, 0.0, 0.0),
    27: (0.0, 1.68281e-05, -1.55443e-07, 2.03654e-09, -1.20687e-11, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d9, d13, d15, d20, d27, d29):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (70.431, 2.3, 1.804),  # 1
        (32.999, 4.0, None),
        (-76.034, 4.0, 1.53111),
        (114.794, 15.1, None),
        (INF, 0.0, None),  # 5
        (INF, 43.0, 1.5168),
        (INF, 2.13, None),
        (179.752, 3.47, 1.84666),
        (-91.418, d9, None),
        (-48.291, 1.6, 1.43875),  # 10
        (19.317, 7.32, None),
        (176.846, 6.0, 1.834),
        (52.309, d13, None),
        (29.101, 4.19, 1.72),
        (84.911, d15, None),  # 15
        (36.651, 3.17, 1.697),
        (142.042, 0.3, None),
        (15.555, 5.19, 1.497),
        (-312.383, 0.3, None),
        (INF, d20, None),  # 20
        (102.077, 1.6, 1.834),
        (9.596, 5.1, 1.48749),
        (-447.319, 3.17, None),
        (-12.654, 2.93, 1.8),
        (-16.937, 0.3, None),  # 25
        (75.062, 3.9, 1.48749),
        (-26.904, d27, None),
        (INF, 1.0, 1.5168),
        (INF, d29, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9746652B2/example-12")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
