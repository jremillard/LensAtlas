"""Projection lens, 13 elements, focal length 1. Optiland 0.7.1.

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

POSITIONS = {  # d8, d10, d26
    1: (1.049, 0.297, 0.001757974),
    2: (1.045, 0.302, 0.00074132),
}


def rows(d8, d10, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (2.815, 0.561, 1.7292),  # 1
        (8.263, 0.01, None),
        (2.249, 0.148, 1.7725),
        (1.37, 0.378, None),
        (3.838, 0.126, 1.8061),  # 5
        (1.386, 0.519, None),
        (-2.598, 0.096, 1.8467),
        (3.262, d8, None),
        (-270.676, 0.364, 1.6968),
        (-2.378, d10, None),  # 10
        (3.144, 0.105, 1.8052),
        (1.401, 0.444, 1.7847),
        (INF, 0.842, None),
        (INF, 0.955, None),
        (116.062, 0.096, 1.7725),  # 15
        (1.91, 0.08, None),
        (41.372, 0.432, 1.5814),
        (-0.781, 0.207, 1.8467),
        (-2.108, 0.26, None),
        (32.236, 0.399, 1.497),  # 20
        (-1.664, 0.01, None),
        (3.28, 0.526, 1.603),
        (-2.054, 0.092, 1.7552),
        (-4.061, 0.52, None),
        (INF, 1.881, 1.5163),  # 25
        (INF, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7880973B2/example-3")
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
