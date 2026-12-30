"""Projection lens, 15 elements, 15.93 mm, f/2.29. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16  # not given in the patent
EPD = 0.8  # no value depends on it

ROWS = [  # radius, thickness, index
    (58.957, 3.04, 1.5168),  # 1
    (-988.89, 1.14, None),
    (34.363, 1.2, 1.80518),
    (11.831, 4.01, None),
    (79.541, 1.2, 1.80518),  # 5
    (17.857, 3.53, None),
    (-41.517, 1.6, 1.8042),
    (40.347, 5.0, 1.71736),
    (-17.256, 0.97, None),
    (-13.865, 1.4, 1.5168),  # 10
    (92.438, 0.1, None),
    (60.711, 5.1, 1.58144),
    (-20.652, 2.0, None),
    (-19.416, 3.5, 1.5168),
    (-18.591, 25.98, None),  # 15
    (-2007.69, 5.0, 1.5168),
    (-33.991, 2.4, None),
    (57.339, 6.0, 1.5168),
    (-19.047, 5.0, 1.8042),
    (45.56, 2.2, None),  # 20
    (41.552, 6.0, 1.5168),
    (-26.131, 0.2, None),
    (41.611, 1.41, 1.8061),
    (16.337, 6.1, 1.5168),
    (-323.311, 34.0, None),  # 25
    (-100.0, 3.0, 1.7725),
    (-44.0, 0.66, None),
    (INF, 3.0, 1.48745),
    (INF, 0.6425225, None),  # 29
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7486450B2/table-8")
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
