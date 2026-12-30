"""Projection lens, 14 elements, 15.97 mm, f/2.29. Optiland 0.7.1.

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
    (32.232, 1.2, 1.834),  # 1
    (15.426, 4.38, None),
    (97.82, 2.96, 1.80518),
    (-54.07, 0.2, None),
    (229.321, 1.24, 1.7725),  # 5
    (13.45, 5.24, None),
    (-24.982, 2.46, 1.80518),
    (17.389, 8.5, 1.72342),
    (-32.334, 0.2, None),
    (140.172, 4.23, 1.80518),  # 10
    (-39.457, 2.9, None),
    (-21.673, 3.46, 1.48749),
    (-18.133, 25.41, None),
    (-52.526, 7.96, 1.48749),
    (-15.651, 2.59, 1.8042),  # 15
    (25.512, 6.15, 1.62374),
    (-28.648, 0.2, None),
    (34.154, 5.96, 1.48749),
    (-32.542, 0.2, None),
    (41.205, 1.2, 1.834),  # 20
    (15.797, 7.17, 1.48749),
    (-320.015, 34.0, None),
    (-100.0, 3.0, 1.7725),
    (-44.0, 0.63, None),
    (INF, 3.0, 1.48745),  # 25
    (INF, 0.6247508, None),  # 26
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7672065B2/table-6")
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
