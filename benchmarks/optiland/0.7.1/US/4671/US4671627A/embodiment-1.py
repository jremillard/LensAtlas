"""Copying lens, 8 elements, 40.08 mm, f/4. Optiland 0.7.1.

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
DISTANCE = 379.2494  # of the object

ROWS = [  # radius, thickness, index
    (18.95, 1.5, 1.6398),  # 1
    (13.702, 5.6, 1.755),
    (35.146, 0.13, None),
    (11.298, 1.8, 1.7725),
    (13.56, 0.9, 1.71736),  # 5
    (8.129, 4.9, None),
    (INF, 4.9, None),
    (-10.382, 0.9, 1.6398),
    (-17.918, 1.6, 1.755),
    (-14.613, 0.13, None),  # 10
    (-87.155, 5.0, 1.755),
    (-13.56, 1.5, 1.6398),
    (-21.095, 23.757, None),
    (INF, 0.7, 1.51633),
    (INF, 3.40503, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4671627A/embodiment-1")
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
