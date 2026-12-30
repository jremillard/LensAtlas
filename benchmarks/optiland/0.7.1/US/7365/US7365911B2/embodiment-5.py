"""Zoom lens, 12 elements, 6.49 to 43.16 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.32  # no value depends on it

POSITIONS = {  # d8, d13, d16, d20, d22, d28
    1: (0.7, 13.72, 7.32, 3.718, 4.922, 0.604042),
    2: (6.86, 7.56, 4.06, 6.325, 5.575, 0.601748),
    3: (13.02, 1.4, 0.8, 4.986, 10.174, 0.590318),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    15: (0.0, -0.00010151, 2.9427e-07, -6.1442e-08, 3.5164e-09, 0.0),
    20: (0.0, 0.00039845, 6.5552e-07, -1.0875e-07, 1.5572e-08, 0.0),
    21: (0.0, -0.00017899, -2.6901e-05, 1.9058e-06, 4.5581e-08, 0.0),
    22: (0.0, -0.00027435, -1.0766e-05, 4.4548e-07, 1.381e-07, 0.0),
    23: (0.0, -0.0012055, 7.8733e-05, -6.451e-06, 2.6289e-07, -8.6908e-09),
    24: (0.0, -0.0019168, 0.00014866, -6.6183e-06, 6.0755e-09, 1.5276e-09),
}  # fmt: skip


def rows(d8, d13, d16, d20, d22, d28):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (110.7, 0.6, 1.84666),  # 1
        (18.216, 2.1, None),
        (INF, 11.6, 1.90366),
        (INF, 0.2, None),
        (44.729, 1.88, 1.497),  # 5
        (-25.55, 0.2, None),
        (17.973, 1.71, 1.72916),
        (251.466, d8, None),
        (-116.0, 0.5, 1.7859),
        (8.029, 1.24, None),  # 10
        (-14.6, 0.5, 1.72916),
        (8.96, 1.15, 1.92286),
        (63.08, d13, None),
        (INF, 0.6, None),
        (11.3, 1.4, 1.58313),  # 15
        (64.361, d16, None),
        (9.07, 1.23, 1.48749),
        (12.915, 2.72, 1.84666),
        (6.168, 4.0, 1.58913),
        (-32.892, d20, None),  # 20
        (-98.928, 2.5, 1.607),
        (11.552, d22, None),
        (15.315, 2.5, 1.525),
        (-31.24, 0.7, None),
        (INF, 0.5, 1.51633),  # 25
        (INF, 0.9, None),
        (INF, 0.5, 1.51633),
        (INF, d28, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7365911B2/embodiment-5")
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
