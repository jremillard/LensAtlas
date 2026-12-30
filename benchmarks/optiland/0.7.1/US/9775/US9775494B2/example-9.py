"""Endoscope objective, 4 elements, 1 mm, f/3.9. Optiland 0.7.1.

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
    (INF, 0.6063, 1.883),  # 1
    (1.4043, 0.7963, None),
    (INF, 0.9094, 1.521),
    (INF, 0.0606, None),
    (INF, 3.5118, 1.883),  # 5
    (INF, 0.0, None),
    (INF, 0.2215, None),
    (4.1211, 1.3238, 1.755),
    (-4.1211, 0.8039, None),
    (2.4518, 1.6393, 1.58913),  # 10
    (-1.649, 0.4547, 1.92286),
    (-15.6642, 0.6244, None),
    (INF, 0.5305, 1.51633),
    (INF, 0.0152, 1.513),
    (INF, 0.6063, 1.61062),  # 15
    (INF, 0.0151, 1.513),
    (INF, 0.6025, 1.61062),
    (INF, -0.428829, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9775494B2/example-9")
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
