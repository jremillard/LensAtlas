"""Projection lens, 14 elements, 15.94 mm, f/2.29. Optiland 0.7.1.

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
    (51.697, 3.31, 1.62041),  # 1
    (537.648, 0.2, None),
    (33.21, 1.2, 1.8042),
    (10.897, 5.09, None),
    (96.825, 1.2, 1.7725),  # 5
    (22.572, 4.12, None),
    (-43.615, 1.7, 1.8061),
    (13.83, 8.2, 1.757),
    (-59.539, 0.99, None),
    (139.654, 4.08, 1.80518),  # 10
    (-33.608, 4.08, None),
    (-18.909, 3.16, 1.5168),
    (-17.065, 22.05, None),
    (-66.49, 2.57, 1.5168),
    (-22.519, 2.28, None),  # 15
    (-16.191, 1.0, 1.8042),
    (23.233, 5.96, 1.56883),
    (-24.767, 1.44, None),
    (50.144, 6.39, 1.48749),
    (-22.444, 0.2, None),  # 20
    (41.598, 1.2, 1.8061),
    (15.968, 7.12, 1.56883),
    (694.277, 34.0, None),
    (-100.0, 3.0, 1.7725),
    (-44.0, 0.63, None),  # 25
    (INF, 3.0, 1.48745),
    (INF, 0.6270431, None),  # 27
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7619833B2/table-7")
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
