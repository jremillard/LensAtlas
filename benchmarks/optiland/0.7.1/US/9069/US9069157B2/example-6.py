"""Projection zoom lens, 14 elements, 1 to 2 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 17
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d9, d11, d16, d28
    1: (0.0475, 0.0915, 1.1259, 0.0812, 0.0007551193),
    2: (0.5584, 0.1009, 0.6033, 0.0836, 0.000572872),
    3: (1.0962, 0.129, 0.0572, 0.0638, 0.0004066361),
}


def rows(d5, d9, d11, d16, d28):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (2.1667, 0.0484, 1.8044),  # 1
        (0.9901, 0.2014, 1.62299),
        (5.3427, 0.0047, None),
        (1.0698, 0.14, 1.48749),
        (1.8177, d5, None),  # 5
        (3.1758, 0.039, 1.7432),
        (1.0562, 0.0885, None),
        (-3.2217, 0.0562, 1.56732),
        (0.7381, d9, None),
        (0.9637, 0.0779, 1.7552),  # 10
        (5.0182, d11, None),
        (0.8226, 0.0526, 1.72825),
        (0.6002, 0.1314, 1.48749),
        (-1.1992, 0.0047, None),
        (0.5072, 0.0898, 1.48749),  # 15
        (4.0537, d16, None),
        (-1.4134, 0.0468, 1.804),
        (25.3845, 0.0638, None),
        (-0.6841, 0.039, 1.60342),
        (-0.6219, 0.0173, None),  # 20
        (0.4732, 0.0717, 1.80518),
        (0.298, 0.0396, None),
        (8.9972, 0.039, 1.65844),
        (0.4593, 0.0396, None),
        (0.486, 0.0605, 1.713),  # 25
        (-709196.4, 0.6627, None),
        (INF, 0.0468, 1.50847),
        (INF, d28, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9069157B2/example-6")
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
