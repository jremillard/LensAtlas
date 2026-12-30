"""Lithography lens for 436 nm, NA 0.2, example 1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.436  # um
STOP = 8  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (290.079, 17.5, 1.69299),  # 1
    (138.498, 8.846, None),
    (507.317, 17.5, 1.71756),
    (INF, 21.215, None),
    (-129.056, 41.301, 1.59953),  # 5
    (239.801, 39.464, 1.52613),
    (-201.485, 12.896, None),
    (INF, 22.5, 1.52613),
    (-394.84, 1.25, None),
    (292.481, 25.0, 1.52613),  # 10
    (-610.192, 1.25, None),
    (250.061, 27.5, 1.52613),
    (-746.631, 35.913, None),
    (165.337, 39.178, 1.52613),
    (-178.43, 13.75, 1.59953),  # 15
    (103.371, 99.911, None),
    (-97.752, 10.0, 1.54529),
    (343.137, 13.691, None),
    (-341.327, 18.75, 1.71221),
    (-155.958, 35.863, None),  # 20
    (132.625, 27.5, 1.52613),
    (INF, 1.25, None),
    (239.402, 20.0, 1.61529),
    (INF, 1.25, None),
    (219.047, 48.519, 1.61529),  # 25
    (INF, 7.014, None),
    (-234.923, 10.0, 1.71756),
    (259.518, 18.185, None),  # 28
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5260832A/example-1")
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
