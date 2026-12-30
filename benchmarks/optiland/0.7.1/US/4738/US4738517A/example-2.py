"""Copying lens, 8 elements, 100 mm, f/10. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (20.378, 4.928, 1.741),  # 1
    (26.359, 0.068, None),
    (17.241, 2.0, 1.69895),
    (13.834, 5.216, None),
    (96.444, 2.354, 1.4645),  # 5
    (-89.888, 2.705, 1.62374),
    (481.816, 2.899, None),
    (INF, 2.899, None),
    (-481.816, 2.705, 1.62374),
    (89.888, 2.354, 1.4645),  # 10
    (-96.444, 5.216, None),
    (-13.834, 2.0, 1.69895),
    (-17.241, 0.068, None),
    (-26.359, 4.928, 1.741),
    (-20.378, 179.025907, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4738517A/example-2")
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
