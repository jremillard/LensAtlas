"""Camera lens, 7 elements, 5.35 mm, f/1.89. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.27  # no value depends on it

ROWS = [  # radius, thickness, index
    (9.672, 2.259, 1.762),  # 1
    (30.853, 0.1, None),
    (5.617, 1.963, 1.816),
    (2.171, 1.065, None),
    (10.828, 2.859, 1.80518),  # 5
    (17.421, 0.1, None),
    (INF, 0.199, None),
    (-7.377, 0.8, 1.80518),
    (5.47, 1.711, 1.6516),
    (-4.249, 0.351, None),  # 10
    (-12.266, 1.38, 1.7725),
    (-6.301, 0.1, None),
    (11.749, 1.885, 1.6779),
    (-10.933, 3.529, None),
    (INF, 1.541, 1.51633),  # 15
    (INF, 0.1, None),
    (INF, 0.4, 1.51633),
    (INF, 0.222935, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9810885B2/example-4")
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
