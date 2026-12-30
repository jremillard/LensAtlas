"""Lens for reading pictures, 1.84 times larger, 100 mm, f/2.8, embodiment 1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 1.0  # no value depends on it
DISTANCE = 112.4  # of the object

ROWS = [  # radius, thickness, index
    (83.136, 11.03, 1.8042),  # 1
    (-591.34, 0.72, None),
    (40.183, 12.96, 1.8042),
    (417.51, 2.65, 1.69895),
    (27.552, 10.74, None),  # 5
    (INF, 9.67, None),
    (-30.363, 2.54, 1.80518),
    (219.56, 17.97, 1.58144),
    (-42.707, 0.72, None),
    (9336.3, 12.21, 1.834),  # 10
    (-83.907, 221.2565, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5768021A/table-1")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
print(json.dumps(out))
