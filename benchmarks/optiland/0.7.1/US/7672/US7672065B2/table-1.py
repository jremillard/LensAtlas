"""Projection lens, 13 elements, 16.01 mm, f/2.29. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14  # not given in the patent
EPD = 0.8  # no value depends on it

ROWS = [  # radius, thickness, index
    (26.626, 1.26, 1.834),  # 1
    (14.328, 5.49, None),
    (-3101.631, 2.72, 1.80518),
    (-39.554, 0.1, None),
    (-151.432, 1.2, 1.7725),  # 5
    (16.692, 4.78, None),
    (-30.843, 1.98, 1.80518),
    (25.148, 6.9, 1.62004),
    (-28.414, 0.2, None),
    (374.69, 3.7, 1.80518),  # 10
    (-41.814, 3.31, None),
    (-19.502, 3.45, 1.497),
    (-17.172, 38.25, None),
    (-97.056, 3.77, 1.497),
    (-20.546, 2.34, None),  # 15
    (-17.176, 1.42, 1.7725),
    (-34.956, 0.22, None),
    (108.474, 5.11, 1.497),
    (-25.737, 0.2, None),
    (36.34, 1.2, 1.834),  # 20
    (16.707, 7.01, 1.48749),
    (-499.119, 34.0, None),
    (-100.0, 3.0, 1.7725),
    (-44.0, 0.63, None),
    (INF, 3.0, 1.48745),  # 25
    (INF, 0.6280478, None),  # 26
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7672065B2/table-1")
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
