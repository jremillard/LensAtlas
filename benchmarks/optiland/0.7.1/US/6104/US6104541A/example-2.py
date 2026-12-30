"""Collimator for a laser scanner, 15.7 mm, example 2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.78  # no value depends on it

ROWS = [  # radius, thickness, index
    (14.17, 3.37, 1.717),  # 1
    (93.56, 2.01, None),
    (-22.08, 5.0, 1.78472),
    (15.1, 5.0, 1.713),
    (-29.59, 2.22, None),  # 5
    (10.41, 4.58, 1.713),
    (-39.3, 1.87, None),
    (-12.41, 3.2, 1.78472),
    (INF, 3.184435, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6104541A/example-2")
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
out["ratio_5"] = None  # this program cannot calculate it
print(json.dumps(out))
