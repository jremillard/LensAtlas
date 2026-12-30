"""Projection lens, 13 elements, 15.93 mm, f/2.29. Optiland 0.7.1.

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
    (56.346, 3.2, 1.48749),  # 1
    (-629.938, 0.2, None),
    (32.213, 1.2, 1.8042),
    (14.319, 3.75, None),
    (95.988, 1.2, 1.8042),  # 5
    (16.964, 3.49, None),
    (-92.076, 1.2, 1.8042),
    (25.965, 6.9, 1.6727),
    (-22.386, 2.69, None),
    (-15.853, 2.8, 1.80518),  # 10
    (-25.181, 2.68, None),
    (-44.259, 5.53, 1.64769),
    (-22.308, 23.88, None),
    (-208.291, 5.2, 1.48749),
    (-27.81, 4.78, None),  # 15
    (112.109, 4.84, 1.48749),
    (-19.103, 8.14, 1.8061),
    (74.225, 0.75, None),
    (47.892, 6.6, 1.58144),
    (-32.456, 0.2, None),  # 20
    (36.851, 1.4, 1.8042),
    (17.133, 5.95, 1.5168),
    (-387.173, 34.66, None),
    (INF, 3.0, 1.48745),
    (INF, 0.643472, None),  # 25
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7486450B2/table-5")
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
