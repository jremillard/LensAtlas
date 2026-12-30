"""Converter lens, 15 elements, 68.433 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 18
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (108.5252, 2.7, 1.80518),  # 1
    (66.741, 10.3, 1.497),
    (-666.9212, 0.3, None),
    (41.1762, 10.3, 1.497),
    (113.2884, 42.6851, None),  # 5
    (-275.5622, 2.7, 1.68893),
    (-27.508, 1.5, 1.83481),
    (12.2878, 3.2, 1.72151),
    (43.636, 4.0, None),
    (INF, 1.0, 1.5168),  # 10
    (INF, 3.0347, None),
    (24.4828, 1.3, 1.804),
    (9.0381, 2.75, None),
    (-64.2224, 1.1, 1.62041),
    (16.6428, 0.6, None),  # 15
    (13.2531, 2.5, 1.84666),
    (31.0852, 3.0129, None),
    (INF, 1.0, None),
    (25.8727, 2.2, 1.804),
    (-53.1027, 0.2, None),  # 20
    (10.8558, 3.9, 1.6393),
    (-16.3258, 4.0, 1.7847),
    (8.2972, 0.9, None),
    (104.5327, 1.95, 1.48749),
    (-30.4589, 4.45, None),  # 25
    (16.9876, 2.25, 1.8044),
    (41.3698, 20.5395, None),
    (132.1518, 2.5, 1.60602),
    (-36.4729, 1.0, None),
    (INF, 2.76, 1.458504),  # 30
    (INF, 1.441, None),
    (INF, 0.5, 1.5168),
    (INF, 1.328, None),  # 33
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6424465B1/embodiment-1")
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
