"""Projection lens, 12 elements, 15.93 mm, f/2.29. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13  # not given in the patent
EPD = 0.8  # no value depends on it

ROWS = [  # radius, thickness, index
    (30.929, 1.2, 1.80518),  # 1
    (14.147, 5.73, None),
    (-313.656, 3.36, 1.84666),
    (-38.384, 0.2, None),
    (-840.261, 1.2, 1.8042),  # 5
    (15.572, 10.36, None),
    (-1004.301, 3.29, 1.67003),
    (-38.728, 2.44, None),
    (-19.279, 3.88, 1.48749),
    (-15.404, 6.31, None),  # 10
    (49.4, 2.71, 1.84666),
    (256.725, 15.45, None),
    (-27.473, 2.18, 1.8061),
    (31.535, 0.65, None),
    (58.153, 5.25, 1.48749),  # 15
    (-24.976, 5.71, None),
    (42.779, 6.01, 1.48749),
    (-26.871, 0.2, None),
    (43.657, 1.2, 1.8061),
    (16.417, 7.23, 1.48749),  # 20
    (-91.036, 34.0, None),
    (-100.0, 3.0, 1.76182),
    (-44.0, 0.63, None),
    (INF, 3.0, 1.48745),
    (INF, 0.633281, None),  # 25
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7623304B2/table-13")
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
