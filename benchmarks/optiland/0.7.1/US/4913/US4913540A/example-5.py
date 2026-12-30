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
    (103.23, 3.12, 1.68893),  # 1
    (-199.625, 16.6, None),
    (-174.585, 4.03, 1.48749),
    (-72.378, 2.87, 1.804),
    (87.28, 6.0, None),  # 5
    (-49.0, 5.62, 1.76182),
    (-31.011, 4.98, None),
    (-25.206, 4.44, 1.80518),
    (-272.225, 19.75, 1.56873),
    (-40.941, 1.25, None),  # 10
    (-230.941, 19.29, 1.51633),
    (-64.03, 0.62, None),
    (411.48, 24.99, 1.51633),
    (-108.432, 121.6114, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4913540A/example-5")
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
