"""Reproduction lens, 7 elements, 100 mm, f/4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 6
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (30.337, 13.42, 1.74435),  # 1
    (-199.229, 1.44, 1.61673),
    (23.973, 0.94, None),
    (34.145, 1.28, 1.48915),
    (14.094, 5.44, 1.4572),  # 5
    (61.068, 6.71, None),
    (-49.575, 7.16, 1.49845),
    (-21.931, 0.51, None),
    (-19.177, 3.96, 1.61673),
    (137.175, 15.33, 1.79196),  # 10
    (-41.701, 88.43, None),
    (INF, 1.0, 1.51825),
    (INF, 0.01272186, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5121257A/embodiment-2")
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
