"""Projection lens, 14 elements, 15.94 mm, f/2.29. Optiland 0.7.1.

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
    (41.824, 3.72, 1.5168),  # 1
    (335.99, 0.2, None),
    (27.888, 1.2, 1.834),
    (10.481, 5.91, None),
    (-97.181, 1.2, 1.7725),  # 5
    (25.62, 2.96, None),
    (-45.642, 1.57, 1.834),
    (14.612, 7.47, 1.7725),
    (-44.323, 0.64, None),
    (459.729, 4.57, 1.80518),  # 10
    (-30.997, 6.13, None),
    (-19.852, 3.78, 1.497),
    (-16.96, 23.91, None),
    (-1492.142, 2.98, 1.62299),
    (-27.713, 1.69, None),  # 15
    (-18.689, 1.01, 1.7725),
    (19.818, 6.0, 1.56883),
    (-36.23, 1.34, None),
    (42.059, 6.47, 1.497),
    (-23.719, 0.2, None),  # 20
    (41.378, 1.2, 1.834),
    (15.94, 6.98, 1.48749),
    (-588.204, 34.0, None),
    (-100.0, 3.0, 1.7725),
    (-44.0, 0.63, None),  # 25
    (INF, 3.0, 1.48745),
    (INF, 0.6371001, None),  # 27
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7619833B2/table-5")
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
