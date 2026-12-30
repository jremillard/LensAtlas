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
    (57.931, 3.0, 1.5168),  # 1
    (-4318.776, 1.15, None),
    (26.555, 1.2, 1.80518),
    (12.082, 3.97, None),
    (79.183, 1.2, 1.80518),  # 5
    (16.478, 3.45, None),
    (-52.074, 1.8, 1.8042),
    (32.306, 5.0, 1.71736),
    (-18.472, 0.95, None),
    (-14.276, 2.6, 1.5168),  # 10
    (104.858, 1.6, None),
    (91.621, 5.0, 1.58144),
    (-19.414, 0.2, None),
    (-25.821, 3.5, 1.5168),
    (-31.898, 26.11, None),  # 15
    (316.605, 5.0, 1.5168),
    (-31.354, 1.95, None),
    (74.983, 6.0, 1.5168),
    (-19.202, 5.0, 1.8042),
    (51.662, 1.83, None),  # 20
    (39.494, 6.0, 1.5168),
    (-29.476, 0.2, None),
    (42.479, 1.4, 1.8061),
    (16.297, 6.1, 1.5168),
    (-323.311, 34.0, None),  # 25
    (-100.0, 3.0, 1.7725),
    (-44.0, 0.66, None),
    (INF, 3.0, 1.48745),
    (INF, 0.6506972, None),  # 29
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7486450B2/table-7")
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
