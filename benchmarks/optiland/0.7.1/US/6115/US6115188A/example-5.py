"""Telephoto lens, 14 elements, 294.6 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (160.901, 17.5, 1.48749),  # 1
    (-236.537, 1.47, None),
    (109.787, 13.0, 1.43875),
    (-36510.67, 4.1, None),
    (-252.975, 4.5, 1.804),  # 5
    (160.446, 29.63, None),
    (91.963, 17.0, 1.43875),
    (-303.068, 2.44, None),
    (49.41, 5.5, 1.5168),
    (41.061, 34.0, None),  # 10
    (258.07, 4.34, 1.846659),
    (-148.644, 0.24, None),
    (-143.583, 2.2, 1.882997),
    (73.831, 22.64, None),
    (INF, 6.89, None),  # 15
    (86.175, 1.8, 1.846658),
    (37.454, 8.7, 1.740999),
    (-251.183, 1.0, None),
    (72.319, 5.0, 1.846658),
    (-265.5, 1.7, 1.6779),  # 20
    (32.565, 5.09, None),
    (-79.925, 1.65, 1.834807),
    (81.766, 2.0, None),
    (95.485, 4.7, 1.58913),
    (-358.724, 2.5, None),  # 25
    (64.449, 6.0, 1.62041),
    (-323.156, 10.0, None),
    (INF, 2.0, 1.51633),
    (INF, 58.493794, None),  # 29
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6115188A/example-5")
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
