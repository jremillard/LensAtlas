"""Laser scanning lens, 7 elements, 750.68 mm, f/50. Optiland 0.7.1.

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
    (-109.779, 12.87, 1.61405),  # 1
    (-708.195, 10.11, None),
    (-297.934, 37.43, 1.48749),
    (-171.096, 4.36, None),
    (1454.764, 27.87, 1.6968),  # 5
    (-206.712, 39.87, None),
    (1288.277, 21.46, 1.48749),
    (-754.37, 57.19, None),
    (-209.172, 13.0, 1.74),
    (-580.912, 618.41, None),  # 10
    (INF, 84.79, 1.51633),
    (-1086.565, 8.0, None),
    (1086.565, 84.79, 1.51633),
    (INF, 132.8937, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4863250A/example-1")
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
