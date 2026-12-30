"""Copier lens 482.6 mm, F/16, 1:1, with prisms that stretch the image in one direction. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it
DISTANCE = 900.4  # of the object

ROWS = [  # radius, thickness, index
    (96.0, 22.66, 1.589),  # 1
    (-301.0, 5.8, 1.548),
    (90.9, 7.39, None),
    (145.812, 4.5, 1.74),
    (58.25, 1.39, None),  # 5
    (61.303, 6.5, 1.755),
    (166.3, 7.94, None),
    (INF, 6.6, 1.589),
    (INF, 4.1, 1.62),
    (INF, 6.2, None),  # 10
    (INF, 5.44, 1.62),
    (INF, 8.6, 1.589),
    (INF, 6.38, None),
    (-166.3, 6.5, 1.755),
    (-61.303, 1.39, None),  # 15
    (-58.25, 4.5, 1.74),
    (-145.812, 7.39, None),
    (-90.9, 5.8, 1.548),
    (301.0, 22.66, 1.589),
    (-96.0, 892.6208, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4017160A/example-1")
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
out["magnification"] = magnification(lens)
out["track"] = None  # this program cannot calculate it
print(json.dumps(out))
