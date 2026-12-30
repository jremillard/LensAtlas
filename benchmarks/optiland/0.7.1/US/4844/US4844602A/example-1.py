"""Telephoto lens, 10 elements, 300 mm, f/2.8. Optiland 0.7.1.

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
    (121.6, 16.5, 1.43387),  # 1
    (-1826.7, 1.2, None),
    (131.22, 16.0, 1.497),
    (-326.54, 2.21, None),
    (-301.77, 5.5, 1.72047),  # 5
    (279.79, 34.44, None),
    (47.58, 6.0, 1.58913),
    (41.94, 38.32, None),
    (-150.05, 6.0, 1.80518),
    (-65.03, 2.5, 1.6134),  # 10
    (-208.82, 31.01, None),
    (-151.19, 5.3, 1.762),
    (-48.99, 2.5, 1.62041),
    (54.48, 9.0, None),
    (63.92, 7.44, 1.64328),  # 15
    (-52.28, 2.5, 1.80518),
    (-217.88, 89.110372, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4844602A/example-1")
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
