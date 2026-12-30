"""Zoom lens, 8 elements, 36 to 66.6 mm, f/3.6 to 5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d13, d17
    1: (20.963, 11.704, 11.21008),
    2: (10.783, 6.959, 26.08838),
    3: (5.33, 6.523, 31.95273),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, 5.346e-06, 9.493e-09, 2.747e-11, 1.128e-13),
    15: (0.0, -1.635e-05, 8.199e-08, -6.834e-10, -1.265e-11),
}  # fmt: skip


def rows(d4, d13, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (-1042.62, 1.73, 1.744),  # 1
        (20.45, 1.46, None),
        (20.13, 4.35, 1.72825),
        (47.39, d4, None),
        (21.57, 2.83, 1.51633),  # 5
        (-84.83, 0.15, None),
        (15.78, 2.78, 1.51633),
        (110.63, 0.62, None),
        (-68.35, 4.47, 1.80518),
        (16.15, 0.7, None),  # 10
        (43.51, 1.73, 1.72825),
        (-36.25, 1.21, None),
        (INF, d13, None),
        (-29.14, 4.62, 1.58347),
        (-16.62, 3.68, None),  # 15
        (-11.64, 1.33, 1.60311),
        (-63.11, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5270866A/example-13")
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
