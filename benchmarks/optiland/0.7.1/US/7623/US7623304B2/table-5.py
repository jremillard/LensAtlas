"""Projection lens, 13 elements, 15.94 mm, f/2.29. Optiland 0.7.1.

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
    (23.892, 1.2, 1.84666),  # 1
    (14.162, 5.36, None),
    (151.828, 3.54, 1.8061),
    (-52.071, 0.2, None),
    (-300.841, 1.2, 1.7725),  # 5
    (15.61, 2.86, None),
    (170.104, 1.2, 1.6727),
    (28.433, 5.83, None),
    (241.256, 7.0, 1.58144),
    (-29.141, 2.18, None),  # 10
    (-17.996, 4.4, 1.5168),
    (-16.164, 0.2, None),
    (71.631, 3.5, 1.84666),
    (2010.855, 22.67, None),
    (-45.206, 1.2, 1.835),  # 15
    (22.346, 5.07, 1.5168),
    (-29.496, 7.66, None),
    (41.067, 7.5, 1.5168),
    (-31.77, 0.2, None),
    (51.811, 1.2, 1.8061),  # 20
    (16.282, 7.0, 1.5168),
    (-125.813, 34.0, None),
    (-100.0, 3.0, 1.7725),
    (-44.0, 0.63, None),
    (INF, 3.0, 1.48745),  # 25
    (INF, 0.6463595, None),  # 26
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7623304B2/table-5")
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
