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
    (119.41, 2.5, 1.8044),  # 1
    (-417.068, 17.7, None),
    (-874.857, 5.0, 1.72342),
    (-41.896, 3.13, 1.60738),
    (74.633, 13.48, None),  # 5
    (-27.145, 3.75, 1.80518),
    (-363.465, 19.4, 1.56873),
    (-40.843, 0.62, None),
    (-113.052, 14.47, 1.51633),
    (-58.732, 0.62, None),  # 10
    (436.689, 16.5, 1.51633),
    (-153.35, 0.63, None),
    (314.905, 16.5, 1.51633),
    (-215.85, 102.902, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4913540A/example-3")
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
