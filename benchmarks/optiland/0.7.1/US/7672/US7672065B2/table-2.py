"""Projection lens, 14 elements, 15.95 mm, f/2.29. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14  # not given in the patent
EPD = 0.8  # no value depends on it

ROWS = [  # radius, thickness, index
    (29.623, 1.2, 1.834),  # 1
    (15.13, 4.79, None),
    (169.84, 2.77, 1.80518),
    (-50.405, 0.2, None),
    (-3436.423, 1.2, 1.8042),  # 5
    (14.444, 5.13, None),
    (-27.012, 1.4, 1.80518),
    (17.852, 7.98, 1.7495),
    (-31.098, 1.06, None),
    (268.532, 3.94, 1.80518),  # 10
    (-39.794, 3.03, None),
    (-21.097, 3.41, 1.497),
    (-17.958, 28.17, None),
    (-92.353, 4.59, 1.5168),
    (-21.593, 2.54, None),  # 15
    (-16.555, 1.01, 1.8061),
    (22.631, 6.1, 1.60342),
    (-29.459, 0.2, None),
    (43.811, 6.41, 1.497),
    (-23.607, 0.21, None),  # 20
    (42.444, 1.2, 1.834),
    (16.494, 7.29, 1.48749),
    (-145.343, 34.0, None),
    (-100.0, 3.0, 1.7725),
    (-44.0, 0.63, None),  # 25
    (INF, 3.0, 1.48745),
    (INF, 0.6239591, None),  # 27
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7672065B2/table-2")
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
