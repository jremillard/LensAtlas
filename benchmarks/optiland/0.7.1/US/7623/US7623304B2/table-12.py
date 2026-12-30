"""Projection lens, 13 elements, 15.93 mm, f/2.29. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15  # not given in the patent
EPD = 0.8  # no value depends on it

ROWS = [  # radius, thickness, index
    (32.036, 1.2, 1.8061),  # 1
    (14.995, 4.34, None),
    (67.902, 3.71, 1.702),
    (-71.504, 0.2, None),
    (41.502, 1.2, 1.8042),  # 5
    (13.945, 3.1, None),
    (824.499, 1.2, 1.8042),
    (23.579, 8.04, None),
    (214.283, 3.6, 1.51742),
    (-35.156, 2.26, None),  # 10
    (-18.543, 3.85, 1.48749),
    (-15.104, 0.2, None),
    (40.202, 3.01, 1.84666),
    (155.487, 18.77, None),
    (-27.788, 1.2, 1.8061),  # 15
    (26.727, 6.88, 1.48749),
    (-26.546, 1.08, None),
    (39.821, 5.77, 1.48749),
    (-30.496, 0.2, None),
    (57.481, 1.2, 1.834),  # 20
    (18.66, 6.48, 1.48749),
    (-114.639, 34.0, None),
    (35.0, 20.0, 1.5168),
    (INF, 0.63, None),
    (INF, 3.0, 1.48745),  # 25
    (INF, 0.6521705, None),  # 26
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7623304B2/table-12")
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
