"""Zoom lens, 10 elements, 4.344 to 42.886 mm, f/1.854 to 2.626. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11  # not given in the patent
EPD = 0.22  # no value depends on it

POSITIONS = {  # d5, d10, d14, d17, d19
    1: (0.8, 13.25, 4.792, 2.0, 3.645401),
    2: (9.418, 4.632, 1.162, 5.63, 3.645631),
    3: (12.161, 1.89, 4.792, 2.0, 3.643174),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (-0.597319, -0.00018176, -7.5302e-06, 2.56976e-07, -6.52307e-09),
    14: (0.342145, 0.000189782, -1.0176e-05, 3.81949e-07, -2.26979e-08),
    17: (-21.5688, -0.000235784, 3.68488e-05, -1.84785e-06, 6.62663e-08),
}  # fmt: skip


def rows(d5, d10, d14, d17, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (36.009, 0.9, 1.80518),  # 1
        (16.984, 4.9, 1.58913),
        (-66.65, 0.15, None),
        (14.233, 2.7, 1.60311),
        (41.145, d5, None),  # 5
        (44.785, 0.6, 1.7725),
        (5.156, 1.9, None),
        (-6.139, 0.6, 1.6779),
        (5.845, 1.8, 1.80518),
        (147.19, d10, None),  # 10
        (7.283, 2.8, 1.60311),
        (-20.099, 0.82, None),
        (36.025, 0.7, 1.80518),
        (10.417, d14, None),
        (8.208, 0.7, 1.80518),  # 15
        (5.69, 3.0, 1.51633),
        (-15.764, d17, None),
        (INF, 4.0, 1.51633),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5396367A/embodiment-1")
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
