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
    (70.489, 3.0, 1.5168),  # 1
    (-260.316, 1.15, None),
    (36.942, 1.2, 1.80518),
    (12.782, 3.82, None),
    (154.147, 1.2, 1.80518),  # 5
    (18.891, 3.62, None),
    (-32.477, 1.73, 1.8042),
    (32.49, 5.0, 1.74077),
    (-18.951, 1.42, None),
    (-13.373, 1.4, 1.71736),  # 10
    (-22.882, 0.1, None),
    (-48.045, 5.7, 1.71736),
    (-19.558, 30.47, None),
    (232.465, 4.89, 1.51742),
    (-27.481, 1.39, None),  # 15
    (118.905, 6.0, 1.48749),
    (-18.003, 5.0, 1.8042),
    (54.195, 2.95, None),
    (39.606, 6.2, 1.48749),
    (-27.838, 0.2, None),  # 20
    (34.934, 1.4, 1.8061),
    (15.755, 6.3, 1.48749),
    (-323.311, 34.0, None),
    (-100.0, 3.0, 1.7725),
    (-44.0, 0.66, None),  # 25
    (INF, 3.0, 1.48745),
    (INF, 0.6434877, None),  # 27
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7486450B2/table-3")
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
