"""Zoom lens, 11 elements, 4.148 to 55.399 mm, f/1.47 to 1.87. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11  # not given in the patent
EPD = 0.21  # no value depends on it

POSITIONS = {  # d5, d10, d14, d17, d19
    1: (0.7, 20.53, 6.8579, 1.9339, 2.558601),
    2: (15.411, 5.819, 2.6329, 6.1589, 2.552553),
    3: (18.7254, 2.5046, 5.2998, 3.492, 2.548926),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, 2.67714e-05, 1.10176e-06, -4.88865e-07, 7.01752e-09),
    11: (0.0, -0.000208517, -1.47207e-06, 2.74551e-08, -7.22693e-10),
    12: (0.0, 0.000160091, -2.12074e-06, 7.70408e-08, -1.18345e-09),
    15: (0.0, -0.000111041, -1.71137e-06, 4.77328e-08, -1.05368e-09),
}  # fmt: skip


def rows(d5, d10, d14, d17, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (48.971, 1.2, 1.84666),  # 1
        (24.189, 7.3, 1.62041),
        (-262.0, 0.2, None),
        (21.621, 4.3, 1.6968),
        (64.086, d5, None),  # 5
        (65.769, 0.8, 1.7725),
        (5.836, 3.35, None),
        (-9.174, 0.8, 1.66547),
        (7.072, 2.5, 1.80518),
        (INF, d10, None),  # 10
        (8.801, 4.3, 1.66547),
        (-20.369, 1.0, None),
        (29.59, 0.8, 1.84666),
        (8.73, d14, None),
        (11.44, 4.3, 1.60602),  # 15
        (-8.13, 0.8, 1.80518),
        (-16.2, d17, None),
        (INF, 4.0, 1.51633),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5940221A/example-1")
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
