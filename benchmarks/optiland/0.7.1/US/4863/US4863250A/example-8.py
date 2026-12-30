"""Laser scanning lens, 8 elements, 750.51 mm, f/50. Optiland 0.7.1.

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
    (-104.848, 18.01, 1.51112),  # 1
    (1227.93, 38.0, 1.72342),
    (-495.112, 4.55, None),
    (-568.344, 40.0, 1.48749),
    (-195.633, 17.17, None),  # 5
    (-953.79, 13.0, 1.80518),
    (777.368, 10.59, None),
    (948.224, 51.19, 1.48749),
    (-337.32, 1.5, None),
    (2331.561, 33.29, 1.6968),  # 10
    (-752.8, 978.03, None),
    (INF, 50.0, 1.51633),
    (-2269.202, 8.0, None),
    (2269.202, 50.0, 1.51633),
    (INF, 79.1669, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4863250A/example-8")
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
