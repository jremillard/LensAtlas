"""Reproduction lens, 5 elements, 30.59 mm, f/5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it
DISTANCE = 198.062  # of the object

ROWS = [  # radius, thickness, index
    (13.355, 1.78, 1.772),  # 1
    (38.957, 0.64, None),
    (-52.772, 1.98, 1.64),
    (14.188, 1.99, None),
    (INF, 0.0, None),  # 5
    (20.0, 4.97, 1.772),
    (-18.385, 0.32, None),
    (-13.512, 5.8, 1.847),
    (-17.011, 9.33, None),
    (-10.367, 1.57, 1.699),  # 10
    (-23.401, 16.37045, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6507444B2/example-a")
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
