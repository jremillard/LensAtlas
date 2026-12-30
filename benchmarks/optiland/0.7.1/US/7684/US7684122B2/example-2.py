"""Zoom lens, 11 elements, 5.07 to 17.4 mm, f/3.5 to 4.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.25  # no value depends on it

POSITIONS = {  # d6, d11, d14, d17
    1: (0.6, 10.55, 5.97, 1.51),
    2: (6.55, 4.6, 4.13, 3.36),
    3: (10.64, 0.5, 2.05, 5.44),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -0.000179166, -4.73057e-09, -2.98332e-09, 0.0),
    5: (0.0, -0.000123552, -1.59616e-07, -7.97986e-09, -3.77581e-11),
    6: (0.0, 5.80825e-05, 3.64807e-08, -1.36016e-08, 1.80629e-10),
    12: (0.0, -0.000130705, -1.84239e-05, 5.36309e-06, -3.20137e-07),
    13: (0.0, 8.59092e-05, -2.59294e-05, 7.40107e-06, -4.60471e-07),
    15: (0.0, -0.000373446, 1.40361e-05, -2.39746e-06, 1.26173e-07),
}  # fmt: skip


def rows(d6, d11, d14, d17):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (-153.902, 0.8, 2.0017),  # 1
        (12.979, 1.91, None),
        (INF, 8.5, 1.90366),
        (INF, 0.3, None),
        (10.604, 2.58, 1.80139),  # 5
        (-74.045, d6, None),
        (180.77, 0.5, 1.883),
        (7.336, 1.28, None),
        (-14.37, 0.45, 1.883),
        (8.729, 1.15, 1.92286),  # 10
        (-62.471, d11, None),
        (8.946, 1.54, 1.6779),
        (-116.82, 1.0, None),
        (INF, d14, None),
        (9.447, 2.58, 1.62299),  # 15
        (-6.914, 0.54, 1.92286),
        (-12.28, d17, None),
        (-20.311, 0.5, 2.0033),
        (5.042, 3.1, 1.51633),
        (-23.168, 0.9, None),  # 20
        (11.413, 1.8, 1.84666),
        (14.325, 3.32, None),
        (INF, 0.5, 1.5168),
        (INF, 0.5, None),
        (INF, 0.5, 1.5168),  # 25
        (INF, 0.37, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7684122B2/example-2")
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
