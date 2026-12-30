"""Reproduction lens, 11 elements, 1 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (-33.8952, 0.2598, 1.49593),  # 1
    (-5.9913, 0.9724, None),
    (1.7523, 0.2485, 1.65306),
    (-12.1051, 0.0027, None),
    (0.923, 0.2224, 1.75176),  # 5
    (1.5059, 0.0741, None),
    (-89.4819, 0.1188, 1.52619),
    (0.4651, 0.2901, None),
    (-0.4534, 0.0927, 1.80878),
    (5.2371, 0.2969, 1.65306),  # 10
    (-0.766, 0.0038, None),
    (3.0174, 0.0741, 1.69992),
    (0.9575, 0.2969, 1.65306),
    (-1.1374, 0.0038, None),
    (1.7454, 0.1558, 1.65306),  # 15
    (INF, 0.0253, None),
    (0.8624, 0.1853, 1.75376),
    (0.5138, 0.424, 1.65306),
    (1.1629, 0.2768165, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4200352A/embodiment-2")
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
