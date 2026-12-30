"""Zoom lens, 11 elements, 37 to 100 mm, f/4.9 to 8.2. Optiland 0.7.1.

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
    1: (2.0, 12.097, 8.25835),
    2: (7.243, 6.938, 24.91298),
    3: (17.256, 2.528, 38.82564),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    10: (0.0, -0.00032792, -2.1904e-06, -1.0602e-07, 5.1049e-11, 3.2546e-12),
    16: (0.0, 7.3134e-05, -1.7739e-07, 4.8737e-09, -4.4751e-11, 1.7248e-14),
}  # fmt: skip


def rows(d5, d15, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (50.94, 1.5, 1.84666),  # 1
        (30.29, 2.8, 1.5168),
        (107.036, 0.15, None),
        (18.588, 3.2, 1.5168),
        (49.76, d5, None),  # 5
        (-36.036, 1.0, 1.7725),
        (11.996, 0.103, None),
        (11.391, 1.4, 1.80518),
        (79.932, 3.5, None),
        (56.57, 1.5, 1.4914),  # 10
        (-28.758, 0.204, None),
        (-17.752, 1.0, 1.84666),
        (30.917, 0.106, None),
        (23.479, 3.3, 1.7106),
        (-10.53, d15, None),  # 15
        (-18.618, 2.3, 1.5834),
        (-19.528, 2.0, None),
        (-13.064, 1.1, 1.7545),
        (52.432, 2.7, 1.80518),
        (-167.185, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4983027A/embodiment-4")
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
