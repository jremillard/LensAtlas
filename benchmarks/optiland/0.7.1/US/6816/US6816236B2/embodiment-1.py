"""Lithography lens for 1:1 copies, 405 nm, f 2000, embodiment 1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.4047  # um
STOP = 13
EPD = 1.0  # no value depends on it
DISTANCE = 257.821  # of the object

ROWS = [  # radius, thickness, index
    (-2003.796, 41.193, 1.52975),  # 1
    (-386.136, 1.377, None),
    (331.627, 32.365, 1.52975),
    (-5239.961, 61.49, None),
    (1027.462, 23.09, 1.49898),  # 5
    (-2245.495, 6.199, None),
    (101.047, 31.801, 1.49898),
    (236.865, 5.544, None),
    (95.702, 35.276, 1.50726),
    (174.526, 5.325, None),  # 10
    (222.906, 8.305, 1.65072),
    (52.634, 38.097, None),
    (INF, 38.097, None),
    (-52.634, 8.305, 1.65072),
    (-222.906, 5.325, None),  # 15
    (-174.526, 35.276, 1.50726),
    (-95.702, 5.544, None),
    (-236.865, 31.801, 1.49898),
    (-101.047, 6.199, None),
    (2245.495, 23.09, 1.49898),  # 20
    (-1027.462, 61.49, None),
    (5239.961, 32.365, 1.52975),
    (-331.627, 1.377, None),
    (386.136, 41.193, 1.52975),
    (2003.796, 257.821, None),  # 25
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6816236B2/embodiment-1")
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
# The patent leaves out the minus sign.
out["magnification"] = abs(magnification(lens))
print(json.dumps(out))
