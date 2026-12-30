"""Zoom lens, 7 elements, 4.4 to 8.8 mm, f/2.8 to 4.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.22  # no value depends on it

POSITIONS = {  # d4, d10, d16
    1: (3.63, 2.14, 0.708588),
    2: (1.58, 3.59, 0.704131),
    3: (0.14, 5.65, 0.677339),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.856, -0.000531098, 0.000290922, -6.35097e-05, 5.38366e-06),
    6: (0.057, -0.000233967, 6.09317e-06, 8.12573e-05, -1.66984e-05),
    8: (-33.94, -0.00148982, -0.00135589, 0.0, 0.0),
    14: (0.0, 0.00717227, -0.00062367, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d10, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (-8.544, 0.6, 1.6935),  # 1
        (5.795, 0.44, None),
        (7.279, 0.67, 1.84666),
        (19.919, d4, None),
        (INF, 0.1, None),  # 5
        (3.655, 1.38, 1.6935),
        (-14.166, 0.1, None),
        (9.263, 0.99, 1.788),
        (-2.793, 0.6, 1.68893),
        (3.038, d10, None),  # 10
        (44.064, 1.6, 1.788),
        (-4.323, 0.16, None),
        (-3.912, 1.6, 1.51633),
        (-18.192, 0.1, None),
        (INF, 0.5, 1.51633),  # 15
        (INF, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7540671B2/example-4")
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
