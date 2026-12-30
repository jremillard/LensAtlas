"""Projection lens, 7 elements, 1 mm, f/5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.05  # no value depends on it
DISTANCE = 8.127926  # of the object

ROWS = [  # radius, thickness, index
    (0.4103, 0.0989, 1.72),  # 1
    (-2.1886, 0.1497, None),
    (-0.4378, 0.0595, 1.80518),
    (0.5473, 0.1499, None),
    (-0.5567, 0.1904, 1.60311),  # 5
    (-0.5263, 0.0036, None),
    (5.6929, 0.1218, 1.757),
    (-1.368, 0.0036, None),
    (3.3639, 0.1172, 1.697),
    (-1.539, 0.1, 1.72825),  # 10
    (35.1532, 0.0915, None),
    (0.6849, 0.0815, 1.7725),
    (1.4832, 0.477289, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4441792A/example-17")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["m"] = abs(magnification(lens))
print(json.dumps(out))
