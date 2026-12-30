"""Scanner lens, 4 elements, 21.9 mm, f/5.5. Optiland 0.7.1.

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
DISTANCE = 0.0  # of the object

ROWS = [  # radius, thickness, index
    (INF, 2.8, 1.5168),  # 1
    (INF, 196.82, None),
    (-17.23, 2.5, 1.80518),
    (-64.12, 0.29, None),
    (8.06, 3.0, 1.755),  # 5
    (-33.31, 0.0, None),
    (INF, 1.43, None),
    (-8.59, 3.98, 1.62004),
    (-8.05, 2.42, None),
    (-4.49, 1.73, 1.72825),  # 10
    (-8.51, 14.34, None),
    (INF, 0.7, 1.5168),
    (INF, 0.0, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7599130B2/example-5")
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
out["m"] = magnification(lens)
print(json.dumps(out))
