"""TV camera lens at its wide end with an auxiliary front lens for the 4:3 picture. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 23
EPD = 0.39  # no value depends on it

ROWS = [  # radius, thickness, index
    (-500.0, 2.2, 1.79013),  # 1
    (79.34, 13.48, None),
    (147.06, 11.05, 1.66152),
    (-126.2, 2.5, None),
    (4000.0, 2.2, 1.81263),  # 5
    (101.01, 4.31, None),
    (112.99, 10.63, 1.43496),
    (-180.92, 0.11, None),
    (107.53, 8.38, 1.62032),
    (-399.42, 0.11, None),  # 10
    (57.7, 6.12, 1.73234),
    (130.52, 0.8, None),
    (48.66, 0.71, 1.80399),
    (16.45, 5.95, None),
    (-27.93, 0.71, 1.7762),  # 15
    (31.75, 2.91, None),
    (45.66, 0.71, 1.69401),
    (22.56, 3.65, 1.85503),
    (494.88, 47.36, None),
    (-26.38, 0.71, 1.72692),  # 20
    (36.65, 2.6, 1.81262),
    (1818.2, 5.04, None),
    (INF, 1.51, None),
    (-2704.47, 3.9, 1.58481),
    (-38.74, 0.11, None),  # 25
    (62.32, 6.7, 1.48914),
    (-27.74, 1.1, 1.80932),
    (-155.83, 0.11, None),
    (126.85, 4.0, 1.48914),
    (-71.9, 34.83, None),  # 30
    (-1013.77, 3.95, 1.49394),
    (-44.83, 0.11, None),
    (34.67, 7.25, 1.55098),
    (-39.71, 1.1, 1.83961),
    (26.26, 2.0, None),  # 35
    (37.69, 7.49, 1.51825),
    (-26.67, 1.05, 1.8108),
    (520.28, 0.11, None),
    (94.77, 3.23, 1.51825),
    (-177.63, 0.11, None),  # 40
    (45.59, 6.22, 1.51825),
    (-44.27, 5.0, None),
    (INF, 30.0, 1.60718),
    (INF, 16.2, 1.51825),
    (INF, 5.09079, None),  # 45
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6583939B2/example")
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
