"""Telephoto lens, 15 elements, 490.62 mm, f/4.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (229.536, 14.2, 1.496999),  # 1
    (-687.246, 49.95, None),
    (108.775, 13.3, 1.496999),
    (773.53, 3.0, None),
    (-810.671, 5.0, 1.834807),  # 5
    (203.718, 21.03, None),
    (98.885, 13.5, 1.43387),
    (-1780.918, 0.54, None),
    (74.787, 8.0, 1.51633),
    (52.572, 21.93, None),  # 10
    (374.703, 5.7, 1.805181),
    (-151.41, 3.0, 1.834),
    (111.422, 83.31, None),
    (INF, 3.0, None),
    (106.903, 2.0, 1.846658),  # 15
    (54.226, 9.0, 1.617722),
    (-69.348, 2.0, 1.698947),
    (-220.9, 2.0, None),
    (139.053, 3.8, 1.805177),
    (-154.44, 1.8, 1.603112),  # 20
    (46.963, 4.46, None),
    (-93.888, 1.8, 1.651597),
    (111.389, 2.01, None),
    (103.442, 4.0, 1.572501),
    (-949.623, 3.84, None),  # 25
    (100.368, 4.0, 1.772499),
    (719.633, 5.0, None),
    (INF, 50.0, None),
    (INF, 2.0, 1.51633),
    (INF, 72.980026, None),  # 30
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6115188A/example-14")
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
