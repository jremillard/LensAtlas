"""Projection lens, 8 elements, 100 mm, f/7. Optiland 0.7.1.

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
    (161.831, 2.5, 1.69895),  # 1
    (-230.303, 21.02, None),
    (-709.149, 5.07, 1.80518),
    (-50.002, 1.87, 1.7495),
    (106.436, 10.45, None),  # 5
    (-26.971, 3.75, 1.80518),
    (-348.129, 20.35, 1.56873),
    (-41.819, 0.62, None),
    (-141.815, 13.19, 1.56873),
    (-68.19, 0.62, None),  # 10
    (-927.409, 17.21, 1.51633),
    (-98.818, 0.62, None),
    (414.839, 16.98, 1.51633),
    (-175.857, 121.64, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4913540A/example-2")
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
