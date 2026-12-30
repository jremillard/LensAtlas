"""Zoom lens, 17 elements, 36 to 131 mm, f/4.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 17
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d26, d29, d31
    1: (1.83, 27.14, 1.76, 2.5, 48.589188),
    2: (16.13, 12.84, 10.0, 8.55, 48.596117),
    3: (28.2, 0.77, 14.19, 16.44, 48.585751),
}


def rows(d5, d13, d26, d29, d31):
    """Surfaces 1 to 31: radius, thickness, index."""
    return [
        (138.348, 2.5, 1.80518),  # 1
        (59.235, 8.6, 1.60311),
        (-708.983, 0.12, None),
        (57.659, 5.7, 1.6968),
        (265.892, d5, None),  # 5
        (323.585, 1.5, 1.883),
        (22.256, 4.88, None),
        (-70.172, 1.2, 1.804),
        (54.05, 3.04, None),
        (41.696, 5.0, 1.80518),  # 10
        (-41.442, 0.87, None),
        (-34.082, 1.2, 1.79952),
        (-721.294, d13, None),
        (99.974, 3.5, 1.67003),
        (-80.231, 1.2, 1.804),  # 15
        (-187.247, 1.5, None),
        (INF, 0.5, None),
        (62.327, 2.5, 1.713),
        (117.949, 0.12, None),
        (31.707, 3.3, 1.62004),  # 20
        (74.67, 0.12, None),
        (25.329, 6.8, 1.51742),
        (-197.354, 5.5, 1.84666),
        (18.719, 5.12, None),
        (65.205, 3.4, 1.66672),  # 25
        (-48.987, d26, None),
        (-32.563, 1.2, 1.7725),
        (3199.093, 3.1, 1.57957),
        (-37.012, d29, None),
        (-71.021, 2.8, 1.58913),  # 30
        (-41.935, d31, None),  # 31
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4749265A/example-3")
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
