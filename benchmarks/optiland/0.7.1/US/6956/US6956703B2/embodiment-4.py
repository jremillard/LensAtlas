"""Endoscope objective, 5 elements, 1 mm, f/3.54. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 0.3969, 1.883),  # 1
    (0.9061, 0.6945, None),
    (2.512, 0.9922, 1.51633),
    (32.2766, 0.0595, None),
    (INF, 1.389, 1.883),  # 5
    (-1.9069, 0.2381, None),
    (4.9854, 1.5875, 1.755),
    (-1.4684, 0.4961, 1.92286),
    (-5.1195, 0.4384, None),
    (INF, 0.7937, 1.51633),  # 10
    (INF, 0.4978374, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6956703B2/embodiment-4")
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
radius, thickness, index = ROWS[2]
out["f2"] = focal_length(build([(radius, thickness, index), (ROWS[3][0], 0.0, None)]))
radius, thickness, index = ROWS[4]
out["f3"] = focal_length(build([(radius, thickness, index), (ROWS[5][0], 0.0, None)]))
print(json.dumps(out))
