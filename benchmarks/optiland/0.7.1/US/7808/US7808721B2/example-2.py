"""Zoom lens, 7 elements, 8.14 to 23.43 mm, f/1.85 to 3.48. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.41  # no value depends on it

POSITIONS = {  # d2, d8, d12, d14
    1: (21.66, 4.72, 0.9, 3.14),
    2: (11.45, 10.2, 1.21, 2.14),
    3: (4.17, 18.25, 2.48, 0.33),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (1.18, 0.000140655, -1.80459e-07, 0.0, 0.0),
    2: (-1.851, 7.57636e-05, 8.16426e-07, -3.52579e-09, 0.0),
    3: (0.345, -0.000100415, 9.13285e-07, -5.30604e-08, -1.70089e-09),
    4: (-19.177, -0.000282138, 6.17656e-06, -2.15982e-07, 1.04026e-09),
    8: (0.046, -7.00739e-05, -7.43442e-08, 3.15359e-08, 2.80403e-08),
    11: (9.9, -0.000165424, -2.6228e-06, 0.0, 0.0),
    12: (0.071, 0.000140802, -1.28528e-06, 0.0, 0.0),
    13: (-3.83, -0.000161854, -4.23404e-06, 0.0, 0.0),
    14: (0.0, 0.0, 0.0, -1.27169e-07, 0.0),
}  # fmt: skip


def rows(d2, d8, d12, d14):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (-20.816, 0.9, 1.43875),  # 1
        (25.057, d2, None),
        (37.24, 1.66, 1.6935),
        (-20.795, 0.85, None),
        (INF, 0.0, None),  # 5
        (6.489, 2.89, 1.883),
        (18.77, 0.55, 1.83918),
        (4.726, d8, None),
        (-7.273, 0.8, 1.92286),
        (-10.26, 0.14, None),  # 10
        (73.301, 2.89, 1.6935),
        (-8.705, d12, None),
        (51.991, 1.0, 1.6935),
        (82.598, d14, None),
        (INF, 0.74, 1.54771),  # 15
        (INF, 0.5, None),
        (INF, 0.5, 1.51633),
        (INF, 0.55, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7808721B2/example-2")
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
