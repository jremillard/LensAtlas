"""Zoom lens, 16 elements, 1 to 9.38 mm, f/1.25 to 1.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d13, d30
    1: (0.1639, 4.3865, 0.3524, 0.7349054),
    2: (3.0625, 0.9004, 0.9399, 0.7355969),
    3: (4.3001, 0.3896, 0.2131, 0.7378861),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    17: (0.0, -0.005452, -0.0009316, 0.0001949, -9.252e-05),
}  # fmt: skip


def rows(d5, d10, d13, d30):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (14.793, 0.284, 1.80518),  # 1
        (5.846, 1.056, 1.60311),
        (-15.311, 0.022, None),
        (4.891, 0.556, 1.6968),
        (10.825, d5, None),  # 5
        (16.38, 0.125, 1.834),
        (1.876, 0.537, None),
        (-2.246, 0.102, 1.71299),
        (2.247, 0.397, 1.84666),
        (-18.91, d10, None),  # 10
        (-3.676, 0.136, 1.71999),
        (4.372, 0.295, 1.80518),
        (63.754, d13, None),
        (7.323, 0.636, 1.60311),
        (-3.863, 0.113, None),  # 15
        (INF, 0.227, None),
        (4.7705, 0.75, 1.58313),
        (-6.438, 0.104, None),
        (-4.154, 0.17, 1.84666),
        (51.452, 0.017, None),  # 20
        (2.872, 0.715, 1.51633),
        (-9.362, 1.656, None),
        (-30.712, 0.102, 1.80518),
        (2.01, 0.133, None),
        (4.766, 0.295, 1.60342),  # 25
        (-3.686, 0.017, None),
        (2.038, 0.363, 1.60342),
        (21.291, 0.568, None),
        (INF, 0.681, 1.51633),
        (INF, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4934796A/example-2")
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
