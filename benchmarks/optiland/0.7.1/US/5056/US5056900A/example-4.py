"""Zoom lens, 13 elements, 1 to 5.7 mm, f/1.65 to 1.87. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d12, d27
    1: (0.17, 2.48, 0.22, 0.863745),
    2: (1.74, 0.59, 0.55, 0.857654),
    3: (2.36, 0.36, 0.16, 0.851423),
}


def rows(d5, d10, d12, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (8.403, 0.173, 1.80518),  # 1
        (3.743, 0.791, 1.51633),
        (-9.802, 0.02, None),
        (3.027, 0.458, 1.60311),
        (11.662, d5, None),  # 5
        (22.998, 0.125, 1.7725),
        (1.354, 0.314, None),
        (-1.833, 0.111, 1.6968),
        (1.833, 0.305, 1.84666),
        (INF, d10, None),  # 10
        (-2.348, 0.125, 1.71299),
        (-9.719, d12, None),
        (18.665, 0.347, 1.70154),
        (-2.496, 0.208, None),
        (INF, 0.278, None),  # 15
        (4.604, 0.388, 1.744),
        (-4.604, 0.136, None),
        (-1.914, 0.138, 1.80518),
        (11.168, 0.138, None),
        (4.64, 0.402, 1.7725),  # 20
        (-3.423, 1.208, None),
        (2.715, 0.111, 1.80518),
        (1.502, 0.078, None),
        (2.58, 0.333, 1.71299),
        (-3.965, 0.555, None),  # 25
        (INF, 0.833, 1.51633),
        (INF, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5056900A/example-4")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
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
