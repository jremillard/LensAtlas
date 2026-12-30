"""Reading lens, 5 elements, 100 mm, f/5.6. Optiland 0.7.1.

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
DISTANCE = 884.68  # of the object

ROWS = [  # radius, thickness, index
    (61.778, 7.04, 1.51633),  # 1
    (33.566, 15.08, None),
    (41.283, 10.64, 1.7725),
    (-939.456, 9.98, None),
    (-120.137, 6.34, 1.80518),  # 5
    (49.507, 6.99, None),
    (206.799, 16.34, 1.7725),
    (-57.608, 93.8, None),
    (INF, 4.93, 1.51633),
    (INF, 0.05215678, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4781449A/example-1")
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
