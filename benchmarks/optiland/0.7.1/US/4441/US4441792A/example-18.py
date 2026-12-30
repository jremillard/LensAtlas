"""Projection lens, 7 elements, 1 mm, f/5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (0.4616, 0.1423, 1.72),  # 1
    (-2.5065, 0.1625, None),
    (-0.4707, 0.0522, 1.80518),
    (0.6353, 0.1537, None),
    (-0.5035, 0.1863, 1.60311),  # 5
    (-0.5187, 0.0037, None),
    (3.1351, 0.1227, 1.757),
    (-1.4508, 0.0037, None),
    (2.1422, 0.1286, 1.697),
    (-1.3417, 0.1032, 1.72825),  # 10
    (27.4187, 0.0895, None),
    (0.7259, 0.1182, 1.7725),
    (1.2478, 0.4359178, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4441792A/example-18")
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
