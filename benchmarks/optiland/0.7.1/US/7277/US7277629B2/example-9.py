"""Zoom lens, 13 elements, 5.847 to 29.235 mm, f/2.8 to 3.69. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.29  # no value depends on it

POSITIONS = {  # d5, d10, d14, d21, d23, d27
    1: (1.0, 19.676, 7.347, 1.419, 2.037, 0.989373),
    2: (10.426, 10.27, 2.732, 5.671, 2.385, 0.988544),
    3: (19.656, 1.0, 1.04, 4.167, 5.592, 0.988746),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-0.19853, -6.52478e-06, -7.50313e-09, -3.47208e-11, 4.04015e-14),
    6: (62.83109, 0.00011562, -8.97499e-07, 6.63622e-09, -2.86861e-11),
    12: (-2.48628, 0.000144484, -6.75823e-07, 4.55433e-09, -7.16329e-10),
}  # fmt: skip


def rows(d5, d10, d14, d21, d23, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (116.295, 2.0, 1.75677),  # 1
        (32.4, 3.617, 1.487),
        (90.213, 0.1, None),
        (21.604, 5.493, 1.57081),
        (-191.613, d5, None),  # 5
        (-117.926, 0.8, 1.80386),
        (8.531, 4.472, None),
        (-15.502, 0.8, 1.487),
        (18.007, 2.36, 1.847),
        (-78.902, d10, None),  # 10
        (INF, 1.0, None),
        (10.432, 0.04, 1.5194),
        (9.434, 1.227, 1.54292),
        (16.887, d14, None),
        (22.01, 6.817, 1.487),  # 15
        (-18.362, 0.1, None),
        (23.596, 1.41, 1.69304),
        (184.808, 0.1, None),
        (11.785, 2.577, 1.487),
        (-14.867, 4.109, 1.84191),  # 20
        (8.572, d21, None),
        (10.3, 3.292, 1.74803),
        (29.834, d23, None),
        (INF, 0.927, 1.54892),
        (INF, 0.8, None),  # 25
        (INF, 0.5, 1.5),
        (INF, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7277629B2/example-9")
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
