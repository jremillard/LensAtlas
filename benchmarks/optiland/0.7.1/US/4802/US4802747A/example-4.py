"""Zoom lens, 12 elements, 1 to 2.85 mm, f/1.45. Optiland 0.7.1.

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

POSITIONS = {  # d5, d10, d13, d25
    1: (0.21, 1.64, 0.22, 0.643588),
    2: (0.75, 1.11, 0.15, 0.707885),
    3: (1.33, 0.53, 0.21, 0.64403),
}


def rows(d5, d10, d13, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (6.15, 0.13, 1.80518),  # 1
        (3.078, 0.67, 1.51633),
        (-7.909, 0.02, None),
        (2.611, 0.35, 1.63854),
        (10.892, d5, None),  # 5
        (-51.618, 0.11, 1.6935),
        (1.194, 0.29, None),
        (-1.456, 0.09, 1.49831),
        (1.456, 0.19, 1.84666),
        (3.979, d10, None),  # 10
        (INF, 0.25, None),
        (4.572, 0.19, 1.66672),
        (-4.572, d13, None),
        (1.615, 0.31, 1.65844),
        (-6.197, 0.03, None),  # 15
        (-3.194, 0.11, 1.7552),
        (3.194, 0.88, None),
        (11.948, 0.11, 1.80518),
        (1.751, 0.07, None),
        (3.142, 0.31, 1.60311),  # 20
        (-2.509, 0.02, None),
        (1.553, 0.38, 1.713),
        (-22.722, 0.22, None),
        (INF, 0.59, 1.51633),
        (INF, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4802747A/example-4")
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
