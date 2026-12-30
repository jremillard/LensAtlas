"""Endoscope objective, 6 elements, 1 mm, f/3.045. Optiland 0.7.1.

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
    (3.3197, 0.2583, 1.883),  # 1
    (0.6814, 0.8784, None),
    (1.8634, 0.4254, 1.741),
    (129.9784, 0.2067, None),
    (-61.4126, 0.4274, 1.741),  # 5
    (-1.6314, 0.0572, None),
    (INF, 0.0572, None),
    (3.9424, 0.6651, 1.51633),
    (-0.5959, 0.2287, 1.80518),
    (-1.1681, 0.0517, None),  # 10
    (INF, 0.2859, 1.53172),
    (INF, 0.4031, None),
    (-3.1629, 0.2287, 1.72825),
    (62.5974, 0.5718, None),
    (INF, 0.2859, 1.51633),  # 15
    (INF, -0.1132475, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4806001A/embodiment-4")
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
