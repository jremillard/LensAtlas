"""Converter lens, 9 elements, -71.69 mm. Optiland 0.7.1.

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
    (105.676, 1.0, 1.816),  # 1
    (19.338, 10.47, 1.57501),
    (-44.883, 1.82, None),
    (-41.944, 1.0, 1.755),
    (31.901, 5.93, 1.62606),  # 5
    (-48.054, 9.81, None),
    (-42.612, 1.4, 2.00069),
    (147.729, 9.19, 1.6398),
    (-23.907, 0.25, None),
    (-39.269, 1.2, 1.59282),  # 10
    (53.292, 0.25, None),
    (38.605, 11.66, 1.48749),
    (-27.088, 1.7, 1.59282),
    (-325.325, -97.51425, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10353185B2/embodiment-4")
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
