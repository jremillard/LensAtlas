"""Miniature camera lens, 7 elements, 5.51 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.28  # no value depends on it

ROWS = [  # radius, thickness, index
    (10.793, 2.22, 1.7447),  # 1
    (40.24, 1.0, None),
    (5.854, 1.2, 1.6204),
    (2.238, 1.4, None),
    (24.979, 2.4, 1.7552),  # 5
    (-50.0, 0.2, None),
    (INF, 0.3, None),
    (-5.197, 1.4, 1.7552),
    (7.451, 1.91, 1.6204),
    (-4.337, 0.4, None),  # 10
    (45.233, 1.6, 1.6204),
    (-7.619, 0.2, None),
    (9.881, 1.43, 1.6204),
    (50.0, 2.3, None),
    (INF, 1.5, 1.5163),  # 15
    (INF, 0.64, None),
    (INF, 0.4, 1.5163),
    (INF, 1.5, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10025064B2/table-3")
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
