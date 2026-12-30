"""Telephoto lens, 10 elements, 105 mm, f/2.9. Optiland 0.7.1.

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

ROWS = [  # radius, thickness, index
    (88.674, 4.3, 1.6935),  # 1
    (-717.85, 0.1, None),
    (36.5, 6.0, 1.6935),
    (83.387, 1.9, None),
    (178.643, 2.0, 1.64831),  # 5
    (29.957, 30.61, None),
    (-26.755, 2.0, 1.64831),
    (-270.0, 7.5, 1.6935),
    (-36.626, 0.1, None),
    (385.955, 4.3, 1.72),  # 10
    (-66.238, 3.31, None),
    (-93.0, 3.5, 1.80518),
    (-53.686, 12.66, None),
    (-38.635, 2.0, 1.79631),
    (96.487, 1.5, None),  # 15
    (89.922, 4.2, 1.7481),
    (-83.0, 1.0, None),
    (-83.0, 2.5, 1.75692),
    (-108.548, 41.625757, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5831775A/table-6")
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
