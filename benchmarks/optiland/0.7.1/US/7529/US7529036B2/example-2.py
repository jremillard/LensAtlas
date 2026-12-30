"""Zoom projection lens, 11 elements, 16.75 to 26.71 mm, f/2.21 to 2.93. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12  # not given in the patent
EPD = 0.84  # no value depends on it

POSITIONS = {  # d9, d13, d21, d23
    1: (23.94, 0.5, 33.5, -0.4596534),
    2: (13.51, 1.9, 38.18, -0.5535288),
    3: (5.28, 3.83, 43.83, -0.6896958),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11
    14: (-102.9216983, 0.0015163079, -0.0011456092, 0.00040857646, -5.6920813e-05, 9.7678014e-07, 4.5800943e-07, -1.5635108e-08, -3.68217e-09, 2.339946e-10),
    15: (-2416.728325, 0.0014028474, -0.0010306284, 0.00040780492, -5.5341152e-05, 5.0725079e-07, 4.1678188e-07, 7.126393e-09, -6.1489396e-09, 3.2173875e-10),
}  # fmt: skip


def rows(d9, d13, d21, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (74.725, 5.26, 1.51633),  # 1
        (1007.188, 0.5, None),
        (43.572, 0.9, 1.6516),
        (20.715, 5.56, None),
        (114.142, 0.9, 1.79952),  # 5
        (23.479, 3.65, None),
        (129.456, 4.63, 1.80518),
        (-68.141, 1.5, 1.56384),
        (38.158, d9, None),
        (61.988, 2.9, 1.83481),  # 10
        (-122.337, 22.55, None),
        (30.027, 4.24, 1.56384),
        (-34.762, d13, None),
        (-37.368, 1.0, 1.68893),
        (-107.085, 2.51, None),  # 15
        (-17.164, 0.9, 1.84666),
        (43.946, 0.2, None),
        (52.098, 4.14, 1.60311),
        (-27.831, 0.2, None),
        (-147.678, 4.0, 1.80518),  # 20
        (-21.436, d21, None),
        (INF, 3.0, None),
        (INF, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7529036B2/example-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
