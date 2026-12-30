"""Telephoto lens, 12 elements, 300 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (130.31, 15.76, 1.43387),  # 1
    (-493.45, 0.7, None),
    (119.76, 18.54, 1.497),
    (-453.33, 3.54, None),
    (-334.06, 5.64, 1.72047),  # 5
    (306.37, 31.83, None),
    (48.27, 6.2, 1.58913),
    (42.32, 17.37, None),
    (-223.26, 6.1, 1.80518),
    (-77.02, 2.54, 1.6134),  # 10
    (93.78, 35.8, None),
    (618.33, 5.08, 1.8061),
    (-81.1, 3.05, 1.60311),
    (83.07, 11.34, None),
    (INF, 2.03, 1.51633),  # 15
    (INF, 0.1, 1.4059),
    (INF, 2.03, 1.51633),
    (INF, 2.03, None),
    (133.15, 3.29, 1.72),
    (248.23, 3.34, None),  # 20
    (-528.04, 2.91, 1.8061),
    (-1399.05, 0.11, None),
    (91.88, 7.92, 1.57135),
    (-79.67, 2.58, 1.80518),
    (-237.78, 2.03, None),  # 25
    (INF, 2.03, 1.51633),
    (INF, 0.1, 1.4059),
    (INF, 2.03, 1.51633),
    (INF, 110.534073, None),  # 29
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4844602A/example-3")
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
