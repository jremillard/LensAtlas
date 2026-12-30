"""Zoom lens, 13 elements, 1 to 16.18 mm, f/1.65 to 2.48. Optiland 0.7.1.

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

POSITIONS = {  # d5, d13, d19, d24, d30
    1: (0.17, 8.24, 4.19, 0.71, 0.382675),
    2: (6.84, 1.56, 3.3, 1.6, 0.382831),
    3: (8.12, 0.29, 4.24, 0.66, 0.371736),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    18: (0.00250194, -0.0046583, 0.000170516, -1.24257e-05, 1.06869e-06),
    20: (7.55051, -0.00342569, -0.000305, 2.08802e-05, -1.47323e-05),
}  # fmt: skip


def rows(d5, d13, d19, d24, d30):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (14.325, 0.32, 1.84666),  # 1
        (7.891, 0.99, 1.603112),
        (-364.883, 0.04, None),
        (7.64, 0.6, 1.696797),
        (19.962, d5, None),  # 5
        (10.172, 0.16, 1.882997),
        (1.659, 0.51, None),
        (159.532, 0.16, 1.622992),
        (8.368, 0.28, None),
        (-3.413, 0.16, 1.712995),  # 10
        (24.978, 0.09, None),
        (5.332, 0.41, 1.84666),
        (-9.698, d13, None),
        (INF, 0.57, None),
        (-5.622, 0.14, 1.804),  # 15
        (6.173, 0.32, 1.698947),
        (22.112, 0.13, None),
        (6.412, 0.85, 1.583126),
        (-4.253, d19, None),
        (7.033, 0.51, 1.583126),  # 20
        (-38.453, 0.03, None),
        (5.098, 0.18, 1.84666),
        (2.847, 0.96, 1.48749),
        (-8.306, d24, None),
        (INF, 0.35, 1.51633),  # 25
        (INF, 0.71, None),
        (INF, 0.24, 1.55),
        (INF, 3.54, 1.58913),
        (INF, 0.43, 1.52),
        (INF, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6084722A/example-2")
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
