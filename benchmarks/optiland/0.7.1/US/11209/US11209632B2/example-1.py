"""Projection lens, 7 elements, 31.3 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (-117.14, 5.7, 1.757),  # 1
    (-44.165, 0.7, None),
    (23.414, 4.3, 1.801),
    (721.8, 1.5, None),
    (-68.832, 8.77, 1.69895),  # 5
    (10.518, 2.98, None),
    (INF, 1.79, None),
    (-11.963, 5.13, 1.804),
    (-14.14, 10.4, None),
    (28.305, 4.57, 1.59522),  # 10
    (-36.328, 0.7, None),
    (62.7, 1.0, 1.7495),
    (15.327, 2.32, None),
    (20.1, 9.2, 1.59522),
    (-40.068, 1.4, None),  # 15
    (INF, 20.0, 1.58913),
    (INF, 6.0, None),
    (INF, 1.1, 1.51823),
    (INF, 3.95, None),
    (INF, 0.0, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11209632B2/example-1")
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
