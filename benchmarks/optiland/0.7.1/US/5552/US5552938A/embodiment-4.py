"""Projection lens, 9 elements, 62.4 mm, f/2. Optiland 0.7.1.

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
    (-100.316, 3.0, 1.60311),  # 1
    (64.196, 6.0, None),
    (85.747, 11.51, 1.60311),
    (-85.748, 35.0, None),
    (INF, 15.0, None),  # 5
    (56.769, 6.4, 1.7725),
    (-1514.17, 0.2, None),
    (84.532, 3.52, 1.7859),
    (237.71, 9.72, None),
    (-425.9, 2.0, 1.80518),  # 10
    (42.141, 12.69, None),
    (-27.635, 2.0, 1.64769),
    (-6885.777, 1.75, None),
    (-171.971, 11.85, 1.6968),
    (-37.828, 0.2, None),  # 15
    (1389.573, 8.38, 1.6968),
    (-84.844, 0.2, None),
    (83.352, 8.91, 1.6968),
    (INF, 5.0, None),
    (INF, 59.2, 1.51633),  # 20
    (INF, 0.034957, None),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5552938A/embodiment-4")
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
