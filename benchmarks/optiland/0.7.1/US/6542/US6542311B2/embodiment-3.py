"""Zoom projection lens, 1.15 times. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d10, d14, d16
    1: (0.266, 0.282, 0.132, 0.353),
    2: (0.205, 0.249, 0.275, 0.302),
    3: (0.158, 0.218, 0.407, 0.249),
}


def rows(d6, d10, d14, d16):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (1.917, 0.182, 1.51633),  # 1
        (4.24, 0.008, None),
        (1.705, 0.05, 1.804),
        (0.722, 0.33, None),
        (-3.201, 0.05, 1.48749),  # 5
        (1.812, d6, None),
        (10.702, 0.138, 1.84666),
        (-3.168, 0.008, None),
        (1.197, 0.226, 1.713),
        (-6.481, d10, None),  # 10
        (-18.579, 0.038, 1.7552),
        (1.682, 0.003, None),
        (1.863, 0.144, 1.48749),
        (-1.403, d14, None),
        (1.893, 0.038, 1.713),  # 15
        (0.927, d16, None),
        (-0.474, 0.042, 1.80518),
        (2.715, 0.317, 1.57135),
        (-0.741, 0.008, None),
        (-19.751, 0.275, 1.804),  # 20
        (-1.196, 0.008, None),
        (2.357, 0.238, 1.7725),
        (-6.755, 0.4, None),
        (INF, 1.144, 1.51633),
        (INF, 0.06368278, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6542311B2/embodiment-3")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
