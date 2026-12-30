"""Zoom lens, 17 elements, 16.48 to 34.01 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 17
EPD = 0.82  # no value depends on it

POSITIONS = {  # d9, d16, d23, d31
    1: (26.31, 0.11, 9.55, 38.686388),
    2: (10.54, 5.32, 5.53, 45.640599),
    3: (1.51, 10.67, 0.18, 55.552282),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 1.61425e-05, -2.56938e-08, 3.58029e-11, -2.96463e-14, 1.05468e-17),
    2: (0.0, -4.20003e-07, -8.13666e-09, 2.06654e-11, -1.5409e-14, 0.0),
    5: (0.0, 1.81457e-05, 1.54225e-09, -1.21902e-10, 2.80858e-13, -2.5161e-16),
    31: (0.0, 6.92791e-06, -3.05818e-10, 3.43712e-11, 3.97409e-14, -3.78651e-16),
}  # fmt: skip


def rows(d9, d16, d23, d31):
    """Surfaces 1 to 31: radius, thickness, index."""
    return [
        (288.06, 2.2, 1.772499),  # 1
        (21.847, 9.23, None),
        (179.064, 1.6, 1.772499),
        (35.728, 0.16, 1.5164),
        (45.896, 5.55, None),  # 5
        (-87.955, 1.6, 1.43875),
        (77.176, 0.15, None),
        (41.548, 4.2, 1.720467),
        (302.524, d9, None),
        (53.939, 1.0, 1.805181),  # 10
        (24.342, 5.4, 1.54072),
        (-379.7, 0.15, None),
        (98.598, 2.55, 1.772499),
        (-203.219, 4.58, None),
        (59.105, 3.8, 1.622992),  # 15
        (-80.72, d16, None),
        (INF, 1.9, None),
        (-108.231, 1.4, 1.882997),
        (96.824, 2.41, None),
        (-38.412, 1.1, 1.762001),  # 20
        (22.989, 5.5, 1.84666),
        (-84.335, 1.23, None),
        (INF, d23, None),
        (32.62, 8.5, 1.496999),
        (-21.18, 1.2, 1.84666),  # 25
        (-33.328, 0.2, None),
        (536.674, 1.2, 1.834),
        (20.978, 6.95, 1.496999),
        (-107.98, 0.2, None),
        (209.444, 2.9, 1.6779),  # 30
        (-122.514, d31, None),  # 31
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7593171B2/example-3")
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
