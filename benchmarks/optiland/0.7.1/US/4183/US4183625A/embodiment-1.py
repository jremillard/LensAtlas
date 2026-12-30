"""Wide-angle lens, 14 elements, 100 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (170.588, 18.63, 1.60327),  # 1
    (377.203, 0.49, None),
    (145.875, 4.41, 1.80518),
    (62.5, 17.16, None),
    (107.843, 3.92, 1.78797),  # 5
    (61.52, 20.59, None),
    (369.304, 4.41, 1.80186),
    (107.843, 19.61, 1.53246),
    (-606.387, 0.49, None),
    (134.804, 3.92, 1.74443),  # 10
    (63.461, 16.67, None),
    (128.412, 29.9, 1.7495),
    (-61.765, 3.92, 1.48749),
    (147.059, 10.73, 1.74077),
    (-2237.872, 25.49, None),  # 15
    (-196.078, 4.41, 1.79504),
    (205.882, 19.61, 1.5168),
    (-100.0, 0.49, None),
    (-237.142, 3.92, 1.80537),
    (99.02, 21.08, 1.5168),  # 20
    (-91.313, 0.49, None),
    (2450.98, 15.69, 1.51823),
    (-145.8, 192.17384, None),  # 23
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4183625A/embodiment-1")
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
