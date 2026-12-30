"""Zoom lens, 11 elements, 1 to 11.74 mm, f/1.65 to 2.83. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d16, d19, d21
    1: (0.12, 2.91, 1.58, 1.19, 0.517918),
    2: (2.27, 0.76, 0.56, 2.22, 0.510066),
    3: (2.68, 0.35, 1.52, 1.25, 0.516222),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    12: (-0.0886779, -0.0357128, 0.000477429, -0.00272979, -0.000121393, 0.0),
    17: (-14.2386, 0.0671958, -0.047032, -0.00615653, 0.0484348, -0.0277264),
}  # fmt: skip


def rows(d5, d10, d16, d19, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (7.025, 0.24, 1.84666),  # 1
        (3.865, 1.36, 1.696797),
        (-44.009, 0.04, None),
        (3.157, 0.68, 1.603112),
        (6.783, d5, None),  # 5
        (7.142, 0.12, 1.882997),
        (1.082, 0.57, None),
        (-1.352, 0.28, 1.66532),
        (1.652, 0.34, 1.84666),
        (36.643, d10, None),  # 10
        (INF, 0.19, None),
        (1.683, 0.81, 1.58313),
        (-5.036, 0.12, 1.84666),
        (-5.732, 0.04, None),
        (2.2, 0.13, 1.84666),  # 15
        (1.486, d16, None),
        (2.799, 0.56, 1.58313),
        (-2.485, 0.12, 1.84666),
        (-4.145, d19, None),
        (INF, 0.71, 1.51633),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6344932B1/example-8")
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
