"""Projection lens, 13 elements, 15.94 mm, f/2.29. Optiland 0.7.1.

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
    (29.379, 1.2, 1.801),  # 1
    (14.845, 5.52, None),
    (-225.975, 2.44, 1.80518),
    (-40.518, 0.2, None),
    (-117.999, 1.2, 1.8042),  # 5
    (17.476, 4.12, None),
    (-48.537, 1.4, 1.78472),
    (16.648, 8.3, 1.72047),
    (-41.938, 2.37, None),
    (252.668, 4.09, 1.76182),  # 10
    (-38.078, 2.59, None),
    (-22.121, 3.33, 1.48749),
    (-18.625, 27.28, None),
    (-204.975, 7.66, 1.5168),
    (-20.634, 1.59, None),  # 15
    (-17.025, 1.0, 1.8061),
    (21.797, 5.77, 1.60342),
    (-36.775, 0.75, None),
    (43.917, 6.36, 1.497),
    (-23.89, 0.2, None),  # 20
    (39.854, 1.2, 1.834),
    (16.602, 7.3, 1.48749),
    (-142.188, 34.63, None),
    (INF, 3.0, 1.48745),
    (INF, 0.6222375, None),  # 25
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7672065B2/table-7")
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
