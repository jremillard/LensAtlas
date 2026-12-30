"""Zoom lens, 6 elements, 18.285 to 28.252 mm, f/3.457 to 5.125. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.91  # no value depends on it

POSITIONS = {  # d9, d13, d22
    1: (1.0, 3.34, 4.872292),
    2: (3.54, 0.8, 5.767196),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    8: (-0.0167, 0.0023958, -0.0028856, 0.0013786, -0.00033695, 4.4546e-05, -3.0277e-06, 8.2796e-08),
}  # fmt: skip


def rows(d9, d13, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (INF, 0.3, None),  # 1
        (INF, 1.0, 1.51633),
        (INF, 3.5, None),
        (INF, 1.0, 1.51633),
        (INF, 3.2, None),  # 5
        (INF, 9.0, 1.79952),
        (INF, 1.1, None),
        (9.031, 3.07, 1.51633),
        (25.335, d9, None),
        (INF, 7.46, 1.54869),  # 10
        (INF, 1.2, None),
        (-8.619, 0.8, 1.883),
        (16.984, d13, None),
        (INF, 3.0, 1.6968),
        (-10.101, 0.2, None),  # 15
        (30.5, 2.5, 1.51633),
        (-267.886, 0.2, None),
        (9.835, 4.0, 1.6968),
        (INF, 0.97, 1.84666),
        (17.401, 2.2, None),  # 20
        (INF, 6.5, 1.54869),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5270825A/embodiment-7")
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
print(json.dumps(out))
