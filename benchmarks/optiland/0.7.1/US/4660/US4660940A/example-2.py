"""Camera lens, 8 elements, 100 mm, f/4.1. Optiland 0.7.1.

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
    (2424.571, 8.017, 1.51633),  # 1
    (-614.107, 0.354, None),
    (161.699, 4.424, 1.80518),
    (48.498, 19.715, None),
    (-281.755, 3.54, 1.63854),  # 5
    (66.685, 11.875, None),
    (91.711, 15.928, 1.72151),
    (-293.883, 8.849, None),
    (85.902, 16.37, 1.72151),
    (-443.562, 10.335, None),  # 10
    (44.764, 13.22, 1.51633),
    (-98.593, 5.38, 1.80518),
    (40.207, 8.513, None),
    (1946.735, 6.849, 1.62041),
    (-64.01, 130.668422, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4660940A/example-2")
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
