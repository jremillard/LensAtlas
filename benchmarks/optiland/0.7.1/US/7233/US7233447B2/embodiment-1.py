"""Zoom projection lens, 13 elements, 1 to 1.8 mm, f/1.7 to 2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d10, d13, d15, d22, d26
    1: (1.234, 0.572, 0.523, 0.068, 0.01, -0.028895),
    2: (0.264, 0.245, 0.1, 0.923, 0.874, -0.02881),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.651, -0.01581, 0.01157, 0.003191, 0.0007834),
    4: (-0.091, -0.04116, 0.002111, 0.004449, -0.0001313),
}  # fmt: skip


def rows(d6, d10, d13, d15, d22, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (2.073, 0.177, 1.713),  # 1
        (1.421, 0.316, None),
        (2.089, 0.101, 1.53039),
        (1.275, 0.766, None),
        (-3.322, 0.078, 1.497),  # 5
        (3.322, d6, None),
        (5.592, 0.239, 1.834),
        (-5.592, 0.01, None),
        (3.111, 0.253, 1.801),
        (10.075, d10, None),  # 10
        (-4.674, 0.186, 1.58913),
        (-2.372, 0.071, 1.84666),
        (-6.824, d13, None),
        (3.156, 0.253, 1.7725),
        (-5.74, d15, None),  # 15
        (1.876, 0.101, 1.6398),
        (1.082, 0.459, None),
        (-0.911, 0.066, 1.80518),
        (3.098, 0.381, 1.497),
        (-1.3, 0.01, None),  # 20
        (11.046, 0.351, 1.762),
        (-1.811, d22, None),
        (3.578, 0.303, 1.834),
        (-14.723, 0.626, None),
        (INF, 1.382, 1.51633),  # 25
        (INF, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7233447B2/embodiment-1")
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
