"""Zoom lens, 15 elements, 1 to 5.953 mm, f/1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d12, d29
    1: (0.129, 4.122, 0.426, 0.1095394),
    2: (2.808, 1.054, 0.815, 0.1095489),
    3: (3.952, 0.355, 0.37, 0.1081624),
}


def rows(d5, d10, d12, d29):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (12.398, 0.32, 1.80518),  # 1
        (5.779, 1.21, 1.51633),
        (-20.034, 0.02, None),
        (5.485, 0.74, 1.60311),
        (34.404, d5, None),  # 5
        (25.396, 0.15, 1.7725),
        (2.226, 0.53, None),
        (-2.763, 0.13, 1.6968),
        (2.763, 0.39, 1.84666),
        (-51.376, d10, None),  # 10
        (-3.216, 0.13, 1.6968),
        (-26.708, d12, None),
        (INF, 0.16, None),
        (15.459, 0.61, 1.6968),
        (-3.25, 0.13, None),  # 15
        (3.705, 0.51, 1.713),
        (-31.693, 0.31, None),
        (-3.1, 0.17, 1.80518),
        (-24.3, 0.02, None),
        (2.272, 0.58, 1.6968),  # 20
        (12.203, 0.58, None),
        (3.329, 0.12, 1.80518),
        (1.428, 0.32, None),
        (6.285, 0.43, 1.60311),
        (-3.365, 0.02, None),  # 25
        (1.849, 0.3, 1.51633),
        (5.576, 0.9, None),
        (INF, 0.67, 1.51633),
        (INF, d29, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4525036A/example-8")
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
