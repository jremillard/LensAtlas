"""Projection lens, 7 elements, 1 mm, f/2.34. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (2.6018, 0.2062, 1.7725),  # 1
    (-13.174, 0.0077, None),
    (1.454, 0.1766, 1.92287),
    (3.0253, 0.0691, None),
    (INF, 0.0768, 1.755),  # 5
    (0.4997, 0.5739, None),
    (INF, 0.422, None),
    (-2.2416, 0.1152, 1.92287),
    (5.1883, 0.0461, None),
    (-5.7942, 0.2757, 1.51633),  # 10
    (-0.9959, 0.027, None),
    (6.3667, 0.3609, 1.51633),
    (-1.2076, 0.0077, None),
    (2.3721, 0.2459, 1.58913),
    (-4.9746, 0.2687, None),  # 15
    (INF, 1.4972, 1.63854),
    (INF, 0.4182, None),
    (INF, 0.0845, 1.51633),
    (INF, 0.055, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10310239B2/example-4")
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
