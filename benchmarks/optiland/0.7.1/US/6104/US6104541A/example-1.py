"""Collimator for a laser scanner, 15.7 mm, example 1. Optiland 0.7.1.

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
    (18.45, 3.32, 1.717),  # 1
    (-109.3, 1.18, None),
    (-15.99, 5.0, 1.78472),
    (25.95, 5.0, 1.713),
    (-18.16, 2.83, None),  # 5
    (13.46, 3.89, 1.713),
    (-88.94, 3.05, None),
    (-18.07, 3.91, 1.78472),
    (INF, 3.437407, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6104541A/example-1")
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
