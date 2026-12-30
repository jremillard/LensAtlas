"""Laser scanning lens, 8 elements, 750.65 mm, f/50. Optiland 0.7.1.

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
    (-118.298, 10.0, 1.58913),  # 1
    (1807.895, 8.11, 1.68893),
    (-893.566, 9.62, None),
    (-232.653, 38.45, 1.497),
    (-175.708, 1.0, None),  # 5
    (5316.991, 26.04, 1.7725),
    (-267.213, 7.12, None),
    (2922.684, 39.84, 1.497),
    (-228.526, 31.42, None),
    (-206.286, 13.0, 1.74),  # 10
    (-730.225, 738.62, None),
    (INF, 62.97, 1.51633),
    (-1227.262, 8.0, None),
    (1227.262, 62.97, 1.51633),
    (INF, 153.3942, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4863250A/example-3")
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
