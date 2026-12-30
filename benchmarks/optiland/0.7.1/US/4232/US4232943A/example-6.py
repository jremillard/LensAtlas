"""Head-up display lens, 8 elements, f/1.1. Optiland 0.7.1.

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
    (338.43, 5.328, 1.48749),  # 1
    (1200.222, 0.355, None),
    (123.338, 15.484, 1.48749),
    (-220.187, 3.552, None),
    (-152.639, 3.374, 1.80518),  # 5
    (-253.324, 87.036, None),
    (64.22, 19.581, 1.715),
    (-962.743, 7.773, None),
    (INF, 15.096, 1.80518),
    (INF, 13.155, 1.62096),  # 10
    (INF, 4.7, None),
    (-71.339, 1.539, 1.80518),
    (246.062, 1.576, None),
    (INF, 2.495, 1.52249),
    (INF, 0.0, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4232943A/example-6")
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
