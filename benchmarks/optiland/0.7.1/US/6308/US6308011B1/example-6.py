"""Zoom lens, 8 elements, 1 to 2.9 mm, f/2.4 to 4.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d15, d19
    1: (3.23, 0.64, 0.7546711),
    2: (0.75, 2.21, 0.7415137),
    3: (0.31, 3.0, 0.7438277),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -0.0300542, -0.0161322, -0.000116121, -0.000913813),
    8: (-2.07944, -0.010624, -0.010481, -0.00313028, 0.0),
}  # fmt: skip


def rows(d6, d15, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (5.0939, 0.3258, 1.6935),  # 1
        (1.8792, 0.2006, None),
        (8.7679, 0.1417, 1.68923),
        (1.2272, 0.4576, None),
        (1.887, 0.3258, 1.84666),  # 5
        (4.0681, d6, None),
        (INF, 0.2125, None),
        (2.3279, 0.2267, 1.6935),
        (8.7349, 0.0966, None),
        (1.4154, 0.2833, 1.71),  # 10
        (-17.5041, 0.0483, None),
        (8.0964, 0.3906, 1.80518),
        (0.9504, 0.2833, None),
        (5.6747, 0.2267, 1.60311),
        (-3.4386, d15, None),  # 15
        (6.9568, 0.2408, 1.60311),
        (-5.4791, 0.1097, None),
        (INF, 0.4845, 1.51633),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6308011B1/example-6")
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
