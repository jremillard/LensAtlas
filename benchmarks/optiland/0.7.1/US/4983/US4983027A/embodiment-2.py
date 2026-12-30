"""Zoom lens, 11 elements, 36.2 to 100 mm, f/4.2 to 8.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d15, d20
    1: (2.0, 14.849, 7.338483),
    2: (8.293, 8.556, 22.26135),
    3: (13.162, 3.687, 45.77866),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    10: (0.0, -0.00028476, 2.1778e-06, -1.4027e-07, -6.6607e-11, 3.0716e-12),
    16: (0.0, 7.3338e-05, 3.1545e-07, -1.274e-08, 1.7035e-10, -7.5925e-13),
}  # fmt: skip


def rows(d5, d15, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (49.495, 1.5, 1.84666),  # 1
        (27.604, 2.7, 1.5168),
        (92.133, 0.15, None),
        (17.508, 2.8, 1.5168),
        (52.614, d5, None),  # 5
        (-52.642, 1.1, 1.7725),
        (10.928, 0.496, None),
        (11.309, 1.8, 1.84666),
        (30.212, 3.0, None),
        (63.163, 1.6, 1.4914),  # 10
        (-28.565, 0.911, None),
        (-30.402, 1.0, 1.80518),
        (26.15, 0.678, None),
        (24.828, 3.7, 1.671),
        (-11.737, d15, None),  # 15
        (-26.839, 2.5, 1.4914),
        (-19.399, 1.94, None),
        (-12.773, 1.5, 1.7545),
        (68.985, 2.5, 1.84666),
        (-253.503, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4983027A/embodiment-2")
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
