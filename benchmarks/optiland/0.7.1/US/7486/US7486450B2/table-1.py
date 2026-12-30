"""Projection lens, 15 elements, 16 mm, f/2.29. Optiland 0.7.1.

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
    (57.25, 3.0, 1.5168),  # 1
    (INF, 1.16, None),
    (27.311, 1.2, 1.80518),
    (12.138, 4.07, None),
    (92.547, 1.2, 1.8061),  # 5
    (17.045, 3.74, None),
    (-36.388, 1.2, 1.8042),
    (30.503, 4.98, 1.6727),
    (-18.82, 2.58, None),
    (-13.913, 2.25, 1.72916),  # 10
    (-23.849, 0.2, None),
    (-52.994, 5.0, 1.80518),
    (-33.94, 0.34, None),
    (-54.078, 3.38, 1.48749),
    (-21.051, 27.52, None),  # 15
    (-103.355, 3.04, 1.697),
    (-29.361, 1.29, None),
    (65.511, 4.96, 1.497),
    (-20.364, 4.41, 1.8042),
    (55.62, 5.13, None),  # 20
    (42.848, 6.0, 1.5168),
    (-33.313, 0.2, None),
    (40.041, 1.4, 1.801),
    (16.566, 6.0, 1.48749),
    (-323.311, 34.0, None),  # 25
    (-100.0, 3.0, 1.7725),
    (-44.0, 0.66, None),
    (INF, 3.0, 1.48745),
    (INF, 0.6505584, None),  # 29
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7486450B2/table-1")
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
