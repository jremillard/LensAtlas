"""Projection lens, 11 elements, 15.93 mm, f/2.29. Optiland 0.7.1.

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
    (31.413, 1.2, 1.8061),  # 1
    (14.337, 5.55, None),
    (-784.53, 3.44, 1.6398),
    (-34.88, 0.2, None),
    (-166.996, 1.2, 1.8042),  # 5
    (18.218, 9.34, None),
    (1079.637, 4.77, 1.702),
    (-37.625, 2.22, None),
    (-18.666, 3.24, 1.48749),
    (-15.957, 14.33, None),  # 10
    (56.029, 2.37, 1.80518),
    (1428.885, 8.53, None),
    (-44.745, 6.93, 1.7859),
    (20.221, 6.17, 1.5168),
    (-40.74, 5.77, None),  # 15
    (35.589, 5.88, 1.48749),
    (-33.616, 0.2, None),
    (35.624, 1.2, 1.84666),
    (19.755, 1.05, None),
    (26.066, 4.6, 1.48749),  # 20
    (-186.323, 34.63, None),
    (INF, 3.0, 1.48745),
    (INF, 0.635233, None),  # 23
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7623304B2/table-16")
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
