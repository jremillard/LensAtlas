"""Projection lens, 13 elements, 15.94 mm, f/2.29. Optiland 0.7.1.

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
    (23.162, 1.2, 1.84666),  # 1
    (14.229, 5.1, None),
    (91.351, 3.66, 1.8061),
    (-60.65, 0.2, None),
    (-419.942, 1.2, 1.7725),  # 5
    (14.998, 3.08, None),
    (429.105, 1.2, 1.6727),
    (29.908, 6.95, None),
    (1428.773, 6.4, 1.58144),
    (-29.755, 2.29, None),  # 10
    (-17.754, 3.39, 1.5168),
    (-15.855, 0.2, None),
    (72.581, 2.78, 1.80518),
    (-751.056, 22.75, None),
    (-44.06, 1.2, 1.8042),  # 15
    (23.373, 5.21, 1.48749),
    (-28.004, 6.35, None),
    (39.339, 10.0, 1.48749),
    (-31.348, 0.2, None),
    (44.042, 1.2, 1.8061),  # 20
    (16.48, 6.89, 1.48749),
    (-138.881, 34.0, None),
    (-100.0, 3.0, 1.7725),
    (-44.0, 0.63, None),
    (INF, 3.0, 1.48745),  # 25
    (INF, 0.6467231, None),  # 26
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7623304B2/table-4")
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
