"""Reproduction lens, 6 elements, 37.07 mm, f/4.99. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (13.954, 5.79, 1.6968),  # 1
    (19.636, 0.69, None),
    (-32.67, 1.77, 1.76182),
    (107.889, 0.3, None),
    (INF, 0.99, None),  # 5
    (22.718, 5.93, 1.7725),
    (-18.701, 0.49, None),
    (-11.563, 4.0, 1.80518),
    (-13.383, 4.53, None),
    (-10.656, 1.24, 1.60342),  # 10
    (-15.797, 0.96, None),
    (-11.383, 1.47, 1.62588),
    (-19.209, 2.3, None),
    (INF, 0.7, 1.51633),
    (INF, 1.3, None),  # 15
    (INF, 0.7, 1.51633),
    (INF, 18.453631, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6606207B2/embodiment-3")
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
