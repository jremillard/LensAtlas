"""Projection lens, 12 elements, 15.93 mm, f/2.29. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13  # not given in the patent
EPD = 0.8  # no value depends on it

ROWS = [  # radius, thickness, index
    (29.846, 1.2, 1.80518),  # 1
    (14.376, 5.61, None),
    (-498.171, 3.26, 1.7552),
    (-37.849, 0.2, None),
    (-389.317, 1.2, 1.8042),  # 5
    (15.852, 9.6, None),
    (-255.48, 5.37, 1.834),
    (-37.167, 2.23, None),
    (-18.47, 3.39, 1.48749),
    (-15.619, 10.29, None),  # 10
    (46.651, 2.39, 1.84666),
    (187.637, 11.4, None),
    (-50.506, 1.2, 1.7995),
    (17.137, 16.33, 1.5168),
    (-48.665, 0.2, None),  # 15
    (39.777, 5.84, 1.497),
    (-31.14, 0.2, None),
    (33.24, 1.2, 1.84666),
    (19.508, 1.27, None),
    (27.719, 4.31, 1.48749),  # 20
    (-275.767, 34.0, None),
    (-100.0, 3.0, 1.7725),
    (-44.0, 0.63, None),
    (INF, 3.0, 1.48745),
    (INF, 0.6413048, None),  # 25
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7623304B2/table-14")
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
