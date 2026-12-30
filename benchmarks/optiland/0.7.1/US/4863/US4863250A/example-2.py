"""Laser scanning lens, 7 elements, 750.7 mm, f/50. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (-110.0, 26.03, 1.51454),  # 1
    (-937.216, 7.54, None),
    (-323.053, 38.0, 1.48749),
    (-191.602, 1.0, None),
    (1120.729, 30.98, 1.6485),  # 5
    (-204.127, 27.63, None),
    (2032.027, 38.0, 1.6968),
    (-1505.848, 50.89, None),
    (-202.801, 13.0, 1.80518),
    (-442.114, 640.44, None),  # 10
    (INF, 71.04, 1.51633),
    (-1113.82, 8.0, None),
    (1113.82, 71.04, 1.51633),
    (INF, 139.1863, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4863250A/example-2")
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
