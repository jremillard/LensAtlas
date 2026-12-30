"""Projection lens, 9 elements, 66.2 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (-3916.141, 3.0, 1.60311),  # 1
    (45.381, 7.0, None),
    (69.227, 10.0, 1.60311),
    (-156.151, 10.0, None),
    (INF, 18.0, 1.51633),  # 5
    (INF, 18.0, 1.51633),
    (INF, 5.0, None),
    (70.983, 8.25, 1.7725),
    (-157.324, 0.2, None),
    (87.114, 7.63, 1.7725),  # 10
    (-584.667, 4.02, None),
    (-156.887, 2.0, 1.80518),
    (44.403, 13.14, None),
    (-32.439, 2.0, 1.64769),
    (292.889, 5.98, None),  # 15
    (-76.981, 7.6, 1.7725),
    (-36.391, 0.2, None),
    (-2928.012, 4.66, 1.7725),
    (-192.366, 0.2, None),
    (83.26, 10.08, 1.7725),  # 20
    (-299.57, 4.97, None),
    (INF, 56.0, 1.51633),
    (INF, 1.948638, None),  # 23
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5552938A/embodiment-2")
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
