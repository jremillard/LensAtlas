"""Projection lens, 8 elements, 1 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8  # not given in the patent
EPD = 0.051  # no value depends on it

ROWS = [  # radius, thickness, index
    (2.295, 0.2, 1.8467),  # 1
    (12.291, 0.08, None),
    (1.384, 0.19, 1.6204),
    (0.492, 0.99, None),
    (-0.622, 0.16, 1.7408),  # 5
    (3.544, 0.01, None),
    (INF, 0.18, 1.7725),
    (-0.946, 0.02, None),
    (-4.388, 0.16, 1.497),
    (-1.058, 0.02, None),  # 10
    (20.144, 0.17, 1.7292),
    (-1.363, 1.52, None),
    (-20.682, 0.18, 1.7292),
    (-2.959, 0.02, None),
    (10.344, 0.18, 1.7725),  # 15
    (-3.829, 0.05, None),
    (INF, 0.31, 1.5163),
    (INF, 0.05, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9753261B2/example-1")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
