"""Projection lens, 14 elements, 16.03 mm, f/2.29. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15  # not given in the patent
EPD = 0.8  # no value depends on it

ROWS = [  # radius, thickness, index
    (54.992, 2.88, 1.744),  # 1
    (275.933, 0.2, None),
    (36.846, 1.2, 1.78472),
    (11.498, 5.32, None),
    (-778.005, 1.2, 1.618),  # 5
    (21.369, 8.99, None),
    (180.552, 1.61, 1.8061),
    (32.914, 2.21, None),
    (150.71, 4.5, 1.80518),
    (-28.576, 0.29, None),  # 10
    (359.364, 3.48, 1.8042),
    (-493.444, 4.76, None),
    (-22.617, 3.71, 1.5168),
    (-17.193, 19.86, None),
    (246.813, 3.91, 1.5168),  # 15
    (-20.415, 1.1, None),
    (-18.337, 1.23, 1.757),
    (20.339, 6.75, 1.5168),
    (-38.454, 2.38, None),
    (41.578, 6.23, 1.497),  # 20
    (-25.761, 0.2, None),
    (45.374, 1.2, 1.834),
    (15.607, 6.97, 1.5168),
    (-11535.271, 34.0, None),
    (-100.0, 3.0, 1.7725),  # 25
    (-44.0, 0.63, None),
    (INF, 3.0, 1.48745),
    (INF, 0.6430037, None),  # 28
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7619833B2/table-12")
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
