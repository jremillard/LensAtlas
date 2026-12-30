"""Projection lens, 14 elements, 15.93 mm, f/2.29. Optiland 0.7.1.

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
    (53.769, 3.2, 1.5168),  # 1
    (-1614.044, 0.29, None),
    (26.752, 1.66, 1.8042),
    (12.765, 3.65, None),
    (68.006, 1.2, 1.8042),  # 5
    (15.268, 3.66, None),
    (-48.194, 1.2, 1.8042),
    (34.131, 7.68, 1.69895),
    (-21.387, 1.39, None),
    (-14.551, 3.0, 1.80518),  # 10
    (-23.922, 1.63, None),
    (-45.447, 4.89, 1.702),
    (-21.75, 27.56, None),
    (-232.786, 5.2, 1.5176),
    (-27.179, 1.76, None),  # 15
    (131.09, 5.03, 1.48749),
    (-19.074, 6.04, 1.8045),
    (65.793, 0.51, None),
    (41.955, 6.71, 1.6223),
    (-35.659, 0.54, None),  # 20
    (41.197, 1.4, 1.8042),
    (16.305, 6.14, 1.5168),
    (-319.835, 34.0, None),
    (-100.0, 3.0, 1.76182),
    (-44.0, 0.66, None),  # 25
    (INF, 3.0, 1.48745),
    (INF, 0.6495863, None),  # 27
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7486450B2/table-4")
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
