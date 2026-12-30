"""Copying lens, 8 elements, 40.1 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it
DISTANCE = 378.2154  # of the object

ROWS = [  # radius, thickness, index
    (18.5, 5.9, 1.755),  # 1
    (75.0, 1.5, 1.69895),
    (34.86, 0.13, None),
    (11.5, 1.9, 1.755),
    (14.098, 0.9, 1.68893),  # 5
    (8.201, 4.98, None),
    (INF, 4.98, None),
    (-10.2, 0.9, 1.6727),
    (-23.0, 1.95, 1.755),
    (-14.364, 0.13, None),  # 10
    (-86.0, 1.5, 1.64769),
    (-500.0, 4.5, 1.755),
    (-20.058, 25.808, None),
    (INF, 0.7, 1.51633),
    (INF, 1.12696, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4671627A/embodiment-2")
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
