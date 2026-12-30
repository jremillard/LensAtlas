"""Zoom lens, 8 elements, 100 to 197.96 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d16
    1: (132.53, 149.199176),
    2: (86.5, 165.910722),
    3: (8.29, 222.129302),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 2.8766e-08, 6.5551e-13, 2.4475e-17, -3.4041e-21),
}  # fmt: skip


def rows(d6, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (425.8, 11.42, 1.49171),  # 1
        (94.63, 28.32, None),
        (361.32, 11.42, 1.6223),
        (89.35, 24.28, None),
        (107.94, 15.21, 1.69895),  # 5
        (219.51, d6, None),
        (197.52, 13.04, 1.60311),
        (-810.51, 0.61, None),
        (89.71, 11.31, 1.51633),
        (291.27, 11.84, None),  # 10
        (94.53, 10.28, 1.51633),
        (298.44, 4.79, None),
        (-309.51, 16.58, 1.80518),
        (76.61, 5.07, None),
        (459.96, 12.73, 1.6668),  # 15
        (-104.06, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4400064A/example-1")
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
