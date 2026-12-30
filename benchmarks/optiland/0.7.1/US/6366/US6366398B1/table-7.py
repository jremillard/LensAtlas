"""Microscope objective for the lowest powers, 0.5x, NA 0.025, with an auxiliary lens behind the revolver. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (35.286, 10.0, 1.787971),  # 1
    (152.875, 0.2, None),
    (70.552, 10.5, 1.620409),
    (-83.348, 3.0, 1.7552),
    (109.113, 14.8, None),  # 5
    (-32.066, 2.0, 1.620409),
    (12.504, 4.6, 1.804581),
    (15.986, 117.1, None),
    (-212.087, 4.0, 1.622801),
    (-29.568, 2.0, 1.749501),  # 10
    (-52.013, -766610.0, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6366398B1/table-7")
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
