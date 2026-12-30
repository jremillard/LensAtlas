"""Telephoto lens, 12 elements, 300 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (100.045, 17.9, 1.43387),  # 1
    (-808.652, 1.23, None),
    (108.837, 16.37, 1.497),
    (-382.854, 2.74, None),
    (-306.302, 5.63, 1.8061),  # 5
    (360.823, 12.77, None),
    (53.207, 6.14, 1.58913),
    (42.716, 34.49, None),
    (-241.544, 6.14, 1.80518),
    (-78.521, 2.56, 1.6134),  # 10
    (89.435, 30.43, None),
    (-322.62, 5.42, 1.69895),
    (-57.304, 2.56, 1.7725),
    (1464.781, 11.38, None),
    (54.725, 6.65, 1.618),  # 15
    (1743.956, 0.1, None),
    (67.106, 3.68, 1.48749),
    (179.042, 5.84, None),
    (-325.511, 2.05, 1.60342),
    (41.901, 38.64, None),  # 20
    (130.27, 5.63, 1.60729),
    (-159.288, 10.23, None),
    (INF, 2.05, 1.51633),
    (INF, 71.541532, None),  # 24
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4907868A/example-3")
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
