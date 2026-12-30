"""Relay lens of a lithography illuminator for 157 nm, twice larger. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.1576  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 44.1466  # of the object

ROWS = [  # radius, thickness, index
    (-46.2216, 49.9488, 1.55841),  # 1
    (-82.3304, 0.5706, None),
    (-166.6123, 17.5396, 1.55841),
    (-116.4438, 0.5545, None),
    (-699.5416, 19.822, 1.55841),  # 5
    (-200.1951, 0.8749, None),
    (309.4913, 23.5149, 1.55841),
    (-1273.1979, 57.3418, None),
    (104.5163, 39.8319, 1.55841),
    (80.0414, 163.4516, None),  # 10
    (-205.4711, 39.9773, 1.55841),
    (-152.3686, 187.0236, None),
    (409.6726, 20.2073, 1.55841),
    (293.7478, 49.9905, None),
    (572.9306, 32.3789, 1.55841),  # 15
    (-897.2471, 18.3879, None),
    (334.4892, 45.8774, 1.55841),
    (36393.5512, 357.6868, None),
    (INF, 1.0, 1.55841),
    (INF, 30.23891, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6597511B2/table-1")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE)
# The patent leaves out the minus sign.
out["magnification"] = abs(magnification(lens))
print(json.dumps(out))
