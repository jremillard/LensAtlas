"""Projection lens, 14 elements, focal length 1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.05  # no value depends on it

POSITIONS = {  # d8, d10, d28
    1: (1.001, 0.718, 0.0004953302),
    2: (0.996, 0.723, 0.000301294),
}


def rows(d8, d10, d28):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (2.861, 0.523, 1.804),  # 1
        (7.13, 0.01, None),
        (2.218, 0.147, 1.804),
        (1.368, 0.389, None),
        (3.624, 0.109, 1.7725),  # 5
        (1.316, 0.555, None),
        (-2.694, 0.092, 1.8467),
        (3.449, d8, None),
        (-33.619, 0.351, 1.7725),
        (-2.433, d10, None),  # 10
        (3.204, 0.084, 1.8052),
        (1.342, 0.419, 1.7552),
        (INF, 0.66, None),
        (INF, 0.858, None),
        (137.802, 0.164, 1.8467),  # 15
        (-2.371, 0.121, None),
        (-2.447, 0.084, 1.7495),
        (1.853, 0.104, None),
        (36.608, 0.368, 1.5814),
        (-0.788, 0.084, 1.8467),  # 20
        (-2.122, 0.532, None),
        (136.654, 0.381, 1.497),
        (-1.667, 0.01, None),
        (3.405, 0.512, 1.603),
        (-1.982, 0.095, 1.7847),  # 25
        (-4.027, 0.55, None),
        (INF, 1.881, 1.5163),
        (INF, d28, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7880973B2/example-2")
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
print(json.dumps(out))
