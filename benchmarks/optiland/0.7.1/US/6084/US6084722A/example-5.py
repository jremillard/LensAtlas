"""Zoom lens, 14 elements, 1 to 16.08 mm, f/1.65 to 2.66. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d13, d20, d25, d31
    1: (0.18, 7.64, 3.69, 0.71, 0.550631),
    2: (6.33, 1.49, 2.69, 1.71, 0.551099),
    3: (7.5, 0.32, 3.69, 0.71, 0.549375),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    18: (1.47237, -0.00500687, 0.000211113, -0.000121073, 2.00364e-05),
    21: (8.42316, -0.00236245, -0.00015278, 3.97469e-05, -6.57634e-06),
}  # fmt: skip


def rows(d5, d13, d20, d25, d31):
    """Surfaces 1 to 31: radius, thickness, index."""
    return [
        (14.217, 0.3, 1.84666),  # 1
        (7.567, 0.99, 1.603112),
        (-150.322, 0.04, None),
        (7.145, 0.58, 1.712995),
        (18.637, d5, None),  # 5
        (10.47, 0.16, 1.882997),
        (1.585, 0.49, None),
        (-70.193, 0.14, 1.804),
        (13.662, 0.26, None),
        (-3.438, 0.12, 1.696797),  # 10
        (11.833, 0.09, None),
        (4.726, 0.5, 1.84666),
        (-10.646, d13, None),
        (INF, 0.56, None),
        (-6.993, 0.14, 1.772499),  # 15
        (4.382, 0.42, 1.84666),
        (13.013, 0.15, None),
        (5.89, 0.85, 1.583126),
        (-3.329, 0.17, 1.84666),
        (-4.646, d20, None),  # 20
        (9.039, 0.51, 1.583126),
        (-44.849, 0.03, None),
        (4.69, 0.18, 1.84666),
        (2.832, 0.96, 1.48749),
        (-7.4, d25, None),  # 25
        (INF, 0.35, 1.51633),
        (INF, 0.71, None),
        (INF, 0.24, 1.55),
        (INF, 3.54, 1.58913),
        (INF, 0.43, 1.52),  # 30
        (INF, d31, None),  # 31
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6084722A/example-5")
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
