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
DISTANCE = 8.134188  # of the object

ROWS = [  # radius, thickness, index
    (0.4235, 0.1596, 1.72),  # 1
    (-2.934, 0.156, None),
    (-0.4137, 0.0658, 1.80518),
    (0.5172, 0.1378, None),
    (-0.5814, 0.1784, 1.60311),  # 5
    (-0.5646, 0.0037, None),
    (1.7452, 0.1295, 1.757),
    (-1.0784, 0.0037, None),
    (2.934, 0.1099, 1.697),
    (-1.6199, 0.141, 1.72825),  # 10
    (7.2159, 0.1119, None),
    (0.6834, 0.1345, 1.7725),
    (1.0343, 0.349315, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4441792A/example-13")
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
