"""Zoom lens, 7 elements, 100 to 188.89 mm. Optiland 0.7.1.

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

POSITIONS = {  # d4, d14
    1: (107.19, 115.673212),
    2: (45.04, 138.521332),
    3: (2.73, 167.909931),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -2.0417e-07, -8.5999e-11, 1.853e-14, -1.8008e-17),
}  # fmt: skip


def rows(d4, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (-16991.59, 7.77, 1.49171),  # 1
        (57.51, 23.97, None),
        (82.06, 11.11, 1.69895),
        (122.2, d4, None),
        (109.53, 7.5, 1.60311),  # 5
        (-1134.03, 0.41, None),
        (61.57, 8.93, 1.51633),
        (164.84, 5.95, None),
        (70.0, 6.45, 1.51633),
        (113.31, 7.01, None),  # 10
        (22608.78, 8.57, 1.80518),
        (48.66, 12.66, None),
        (179.72, 6.77, 1.6668),
        (-140.8, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4400064A/example-7")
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
