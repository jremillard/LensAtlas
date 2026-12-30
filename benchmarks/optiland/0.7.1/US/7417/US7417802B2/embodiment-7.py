"""Zoom lens, 19 elements, 1 to 7.45 mm, f/1.66 to 2.95. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 23
EPD = 0.05  # no value depends on it

POSITIONS = {  # d14, d22, d29, d34, d40
    1: (0.29, 10.79, 0.77, 0.93, 0.160342),
    2: (8.6, 2.49, 0.31, 1.39, 0.166844),
    3: (10.18, 0.91, 0.78, 0.93, 0.163318),
}

ASPHERES = {  # surface: K, A4, A6, A8
    19: (0.319964, -0.00081476, 3.43387e-05, 0.0),
    26: (-36.9462, 0.000520021, 5.10133e-05, -3.02259e-06),
}  # fmt: skip


def rows(d14, d22, d29, d34, d40):
    """Surfaces 1 to 40: radius, thickness, index."""
    return [
        (44.646, 0.93, 1.712995),  # 1
        (9.256, 4.79, None),
        (-38.531, 0.85, 1.719995),
        (22.491, 1.68, None),
        (97.614, 2.34, 1.84666),  # 5
        (-19.144, 4.61, None),
        (19.465, 2.8, 1.603112),
        (-19.465, 0.35, None),
        (-186.277, 0.58, 1.84666),
        (10.161, 0.4, None),  # 10
        (13.429, 1.67, 1.48749),
        (-1198.396, 0.06, None),
        (10.478, 1.66, 1.719995),
        (527.489, d14, None),
        (8.123, 0.29, 1.882997),  # 15
        (2.73, 1.12, None),
        (-15.211, 1.2, 1.808095),
        (-4.132, 0.5, 1.8596),
        (6.4, 0.49, None),
        (5.919, 1.14, 1.60342),  # 20
        (-5.919, 0.2, 1.882997),
        (-10.468, d22, None),
        (INF, 0.99, None),
        (-7.326, 0.23, 1.638539),
        (6.214, 1.14, 1.68329),  # 25
        (-18.567, 2.34, None),
        (111.556, 1.61, 1.548141),
        (-4.52, 0.29, 2.0033),
        (-6.535, d29, None),
        (45.509, 0.82, 1.638539),  # 30
        (-12.261, 0.06, None),
        (8.89, 0.29, 1.92286),
        (5.63, 1.49, 1.43387),
        (-14.661, d34, None),
        (INF, 0.85, 1.48749),  # 35
        (INF, 0.26, 1.647689),
        (INF, 1.75, None),
        (INF, 5.84, 1.58913),
        (INF, 1.1, 1.51633),
        (INF, d40, None),  # 40
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7417802B2/embodiment-7")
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
