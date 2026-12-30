"""Zoom lens, 14 elements, 1 to 5.52 mm, f/1.25 to 1.75. Optiland 0.7.1.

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

POSITIONS = {  # d5, d10, d11, d16, d28
    1: (0.153, 2.1992, 1.6231, 0.4302, 0.590197),
    2: (1.588, 0.7642, 0.8344, 1.2189, 0.590227),
    3: (2.04, 0.3126, 0.2552, 1.7981, 0.589805),
}


def rows(d5, d10, d11, d16, d28):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (16.3271, 0.2153, 1.80518),  # 1
        (4.1903, 0.8419, 1.60311),
        (-8.2045, 0.0144, None),
        (2.9687, 0.3636, 1.62299),
        (6.3151, d5, None),  # 5
        (19.4638, 0.1052, 1.6968),
        (1.749, 0.4114, None),
        (-2.1231, 0.0957, 1.6968),
        (2.1236, 0.3061, 1.84666),
        (17.1111, d10, None),  # 10
        (INF, d11, None),
        (111.1357, 0.3157, 1.7495),
        (-3.3613, 0.0144, None),
        (3.6305, 0.5932, 1.62299),
        (-2.3417, 0.1129, 1.84666),  # 15
        (-5.7841, d16, None),
        (-2.0491, 0.1148, 1.5927),
        (-24.8116, 0.7845, None),
        (-56.285, 0.4401, 1.72),
        (-2.6179, 0.0144, None),  # 20
        (5.644, 0.1244, 1.84666),
        (1.9298, 0.2822, None),
        (7.6877, 0.3683, 1.64),
        (-3.9225, 0.0144, None),
        (2.3208, 0.3779, 1.60311),  # 25
        (19.0217, 0.4784, None),
        (INF, 0.4724, 1.51633),
        (INF, d28, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4763998A/example-1")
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
