"""Endoscope objective, 6 elements, 1 mm, f/3.016. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (5.3227, 0.3327, 1.883),  # 1
    (0.7651, 0.4657, None),
    (INF, 0.3327, 1.53172),
    (INF, 0.5089, None),
    (2.3472, 0.3279, 1.741),  # 5
    (-8.0069, 0.2324, None),
    (8.0069, 0.3279, 1.741),
    (-2.3472, 0.0665, None),
    (INF, 0.0665, None),
    (4.0786, 0.5611, 1.51633),  # 10
    (-0.7418, 0.3327, 1.80518),
    (-1.2948, 0.4657, None),
    (-0.9542, 0.3327, 1.72825),
    (-1.8356, 0.6653, None),
    (INF, 0.3327, 1.51633),  # 15
    (INF, -0.07589325, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4806001A/embodiment-3")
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
