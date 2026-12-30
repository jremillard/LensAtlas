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
    (25.792, 1.2, 1.8061),  # 1
    (13.829, 5.81, None),
    (-4285.119, 3.35, 1.69895),
    (-42.912, 0.2, None),
    (294.832, 1.2, 1.8042),  # 5
    (17.116, 2.66, None),
    (300.909, 1.2, 1.713),
    (29.861, 6.66, None),
    (490.737, 3.86, 1.6968),
    (-31.639, 2.48, None),  # 10
    (-17.611, 3.53, 1.48749),
    (-15.388, 0.7, None),
    (49.513, 3.3, 1.76182),
    (219.927, 22.1, None),
    (-40.384, 3.46, 1.8061),  # 15
    (33.158, 0.5, None),
    (45.861, 4.28, 1.48749),
    (-27.318, 6.59, None),
    (35.756, 5.75, 1.48749),
    (-33.958, 0.2, None),  # 20
    (41.922, 1.2, 1.834),
    (16.18, 7.05, 1.48749),
    (-114.691, 34.0, None),
    (-100.0, 3.0, 1.78472),
    (-44.0, 0.63, None),  # 25
    (INF, 3.0, 1.48745),
    (INF, 0.6261261, None),  # 27
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7623304B2/table-2")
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
