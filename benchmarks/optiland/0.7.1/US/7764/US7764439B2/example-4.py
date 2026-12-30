"""Zoom lens, 9 elements, 6.6 to 31.85 mm, f/2.78 to 5.45. Optiland 0.7.1.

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

POSITIONS = {  # d3, d7, d14, d16
    1: (1.08, 10.5, 2.8, 1.46),
    2: (4.28, 6.85, 3.84, 2.0),
    3: (7.25, 3.38, 4.94, 3.24),
    4: (8.78, 1.94, 8.01, 2.59),
    5: (9.51, 0.7, 12.64, 1.48),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-1.734, 3.81503e-05, 1.13065e-05, -4.06931e-07, 5.57665e-09),
    5: (0.0, -0.000822923, -1.09424e-05, 2.08584e-07, -5.80955e-08),
    9: (0.0, -0.0010411, -8.07966e-07, -4.43569e-06, 8.64254e-08),
    12: (0.0, 0.00469718, -8.50261e-06, -1.73554e-05, 4.19191e-06),
    13: (-2317.509, -0.000185235, -9.09826e-05, -0.000232982, 2.8628e-05),
    14: (0.0, 0.000523559, -0.000773655, -1.30728e-05, 9.3815e-06),
    16: (0.0, -0.000335014, 4.7416e-06, 4.18422e-07, -1.57103e-08),
}  # fmt: skip


def rows(d3, d7, d14, d16):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (17.105, 0.9, 1.84666),  # 1
        (13.55, 3.4, 1.497),
        (-65.008, d3, None),
        (-13.94, 1.0, 1.8061),
        (5.016, 1.25, None),  # 5
        (8.993, 1.8, 1.92286),
        (33.594, d7, None),
        (INF, 0.0, None),
        (3.837, 2.64, 1.497),
        (197.151, 0.5, 1.6727),  # 10
        (5.421, 1.5, 1.58913),
        (-8.056, 1.75, None),
        (-45.923, 1.0, 1.6935),
        (4.948, d14, None),
        (10.719, 1.8, 1.48749),  # 15
        (-65.649, d16, None),
        (INF, 0.53, 1.51633),
        (INF, 0.6, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7764439B2/example-4")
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
print(json.dumps(out))
