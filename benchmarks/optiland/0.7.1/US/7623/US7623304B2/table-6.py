"""Projection lens, 13 elements, 15.93 mm, f/2.29. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15  # not given in the patent
EPD = 0.8  # no value depends on it

ROWS = [  # radius, thickness, index
    (23.724, 1.2, 1.84666),  # 1
    (14.336, 5.24, None),
    (130.907, 3.45, 1.8061),
    (-59.858, 0.2, None),
    (333.968, 1.2, 1.7725),  # 5
    (14.625, 3.14, None),
    (2099.863, 2.6, 1.80518),
    (32.924, 5.1, None),
    (264.362, 7.28, 1.58144),
    (-33.192, 2.77, None),  # 10
    (-17.025, 3.96, 1.48749),
    (-15.477, 0.24, None),
    (77.655, 4.0, 1.80518),
    (-135.794, 22.46, None),
    (-51.55, 4.25, 1.8042),  # 15
    (22.396, 5.05, 1.48749),
    (-33.897, 6.64, None),
    (35.133, 6.05, 1.48749),
    (-34.385, 0.2, None),
    (50.056, 1.2, 1.8061),  # 20
    (16.412, 7.15, 1.48749),
    (-90.173, 34.0, None),
    (-100.0, 3.0, 1.7725),
    (-44.0, 0.63, None),
    (INF, 3.0, 1.48745),  # 25
    (INF, 0.6411709, None),  # 26
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7623304B2/table-6")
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
