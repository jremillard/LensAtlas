"""Zoom lens, 11 elements, 1 to 7.51 mm, f/1.7 to 2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d11, d16, d23
    1: (0.11, 2.6, 0.67, 0.5697603),
    2: (0.81, 1.9, 0.44, 0.7932371),
    3: (2.46, 0.25, 1.03, 0.2001882),
}

ASPHERES = {  # surface: K, A4, A6, A8
    13: (0.0, -0.0275955, -0.00829204, 0.00308326),
}  # fmt: skip


def rows(d5, d11, d16, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (8.4167, 0.175, 1.80518),  # 1
        (3.2697, 0.6625, 1.62299),
        (-26.3164, 0.025, None),
        (2.7402, 0.4875, 1.6968),
        (7.2417, d5, None),  # 5
        (9.7829, 0.125, 1.7725),
        (0.9925, 0.3792, None),
        (-3.2264, 0.1, 1.6968),
        (1.551, 0.125, None),
        (1.751, 0.3125, 1.84666),  # 10
        (11.1848, d11, None),
        (INF, 0.1875, None),
        (2.3717, 0.6625, 1.58313),
        (-2.7237, 0.2474, None),
        (-4.8652, 0.1125, 1.69895),  # 15
        (-809.5881, d16, None),
        (17.9351, 0.3206, 1.48749),
        (-4.6554, 0.0188, None),
        (1.9707, 0.125, 1.80518),
        (0.9722, 0.4335, 1.60311),  # 20
        (10.3091, 0.75, None),
        (INF, 0.7462, 1.51633),
        (INF, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5638216A/example-9")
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
