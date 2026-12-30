"""Zoom lens, 14 elements, 1 to 15.43 mm, f/1.65 to 2.65. Optiland 0.7.1.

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

POSITIONS = {  # d5, d13, d20, d31
    1: (0.16, 6.9, 2.99, 0.8456692),
    2: (5.31, 1.76, 1.95, 1.879581),
    3: (6.76, 0.31, 2.96, 0.8537518),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    18: (1.71304, -0.00352919, 0.000132785, -7.87389e-05, 1.36494e-05),
    21: (9.97285, -0.00190572, -8.84882e-05, 3.08971e-05, -5.17678e-06),
}  # fmt: skip


def rows(d5, d13, d20, d31):
    """Surfaces 1 to 31: radius, thickness, index."""
    return [
        (14.448, 0.3, 1.84666),  # 1
        (7.307, 0.99, 1.603112),
        (-68.744, 0.04, None),
        (6.579, 0.57, 1.696797),
        (17.338, d5, None),  # 5
        (7.309, 0.16, 1.882997),
        (1.622, 0.65, None),
        (-5.306, 0.14, 1.882997),
        (8.431, 0.11, None),
        (3.341, 0.58, 1.84666),  # 10
        (-5.076, 0.06, None),
        (-3.356, 0.14, 1.772499),
        (25.317, d13, None),
        (INF, 0.57, None),
        (-5.556, 0.14, 1.772499),  # 15
        (4.91, 0.42, 1.84666),
        (-54.213, 0.55, None),
        (7.365, 0.85, 1.583126),
        (-3.269, 0.17, 1.84666),
        (-5.61, d20, None),  # 20
        (10.245, 0.53, 1.583126),
        (-11.43, 0.03, None),
        (4.85, 0.18, 1.84666),
        (2.832, 0.92, 1.48749),
        (-11.531, 0.35, None),  # 25
        (INF, 0.35, 1.51633),
        (INF, 0.71, None),
        (INF, 0.24, 1.55),
        (INF, 3.54, 1.58913),
        (INF, 0.42, 1.52),  # 30
        (INF, d31, None),  # 31
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6226130B1/example-2")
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
