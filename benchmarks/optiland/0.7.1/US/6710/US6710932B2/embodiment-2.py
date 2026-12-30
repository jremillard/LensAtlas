"""Zoom lens, 10 elements, 3.99 to 77.7 mm, f/1.74 to 3.35. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.2  # no value depends on it

POSITIONS = {  # d5, d10, d13, d18, d20
    1: (0.641, 25.891, 11.335, 4.0, 4.242622),
    2: (20.516, 6.015, 5.758, 9.577, 4.274459),
    3: (25.543, 0.988, 12.623, 2.712, 4.24705),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (-0.2786, -9.47288e-05, 7.40295e-08, -7.294e-10, -2.93142e-11),
    17: (4.6937, -3.89223e-05, 1.19931e-06, -2.16481e-08, -2.34775e-10),
    18: (-58.698, 5.28317e-05, 4.31024e-06, -2.1639e-07, 2.84242e-09),
}  # fmt: skip


def rows(d5, d10, d13, d18, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (54.923, 1.0, 1.84666),  # 1
        (28.108, 4.75, 1.60311),
        (-149.873, 0.12, None),
        (24.418, 2.85, 1.62041),
        (64.511, d5, None),  # 5
        (37.66, 0.55, 1.834),
        (7.181, 2.925, None),
        (-9.001, 0.55, 1.72),
        (8.908, 2.55, 1.84666),
        (-102.083, d10, None),  # 10
        (INF, 0.75, None),
        (10.681, 3.2, 1.49176),
        (52.009, d13, None),
        (12.332, 0.55, 1.84666),
        (6.405, 3.25, 1.713),  # 15
        (-47.893, 1.1, None),
        (-32.965, 1.65, 1.49176),
        (-43.56, d18, None),
        (INF, 2.9, 1.51633),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6710932B2/embodiment-2")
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
