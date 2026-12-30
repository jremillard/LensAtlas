"""Projection lens, 14 elements, 15.93 mm, f/2.29. Optiland 0.7.1.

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
    (52.751, 3.18, 1.48749),  # 1
    (INF, 0.2, None),
    (33.043, 1.24, 1.8042),
    (13.647, 4.05, None),
    (95.922, 1.2, 1.8042),  # 5
    (16.42, 3.6, None),
    (-85.483, 1.2, 1.8042),
    (62.591, 4.61, 1.6398),
    (-19.695, 2.43, None),
    (-16.204, 2.77, 1.713),  # 10
    (-22.105, 6.45, None),
    (-21.019, 5.9, 1.7495),
    (-19.087, 31.21, None),
    (-42.812, 5.2, 1.48749),
    (-23.589, 0.2, None),  # 15
    (78.117, 5.8, 1.48749),
    (-20.355, 1.4, 1.7859),
    (INF, 0.2, None),
    (32.412, 4.68, 1.5168),
    (-58.965, 2.62, None),  # 20
    (78.293, 3.0, 1.8042),
    (16.655, 5.48, 1.5176),
    (INF, 34.0, None),
    (35.0, 20.0, 1.5168),
    (INF, 0.66, None),  # 25
    (INF, 3.0, 1.48745),
    (INF, 0.6257924, None),  # 27
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7486450B2/table-6")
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
