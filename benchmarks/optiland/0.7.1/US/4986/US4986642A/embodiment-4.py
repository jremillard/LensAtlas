"""Endoscope objective, 6 elements, 1 mm, f/8.7. Optiland 0.7.1.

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
    (INF, 0.1138, 1.883),  # 1
    (0.4116, 0.1434, None),
    (0.7405, 0.3301, 1.72825),
    (-0.5552, 0.0911, 1.72916),
    (1.5126, 0.0455, None),  # 5
    (INF, 0.3415, 1.51633),
    (INF, 0.0455, None),
    (INF, 0.1707, 1.51633),
    (-0.6941, 0.148, None),
    (1.4316, 0.2504, 1.51633),  # 10
    (-0.7847, 0.1366, None),
    (-0.6779, 0.0911, 1.84666),
    (-1.4783, 0.148, None),
    (INF, 0.7967, 1.54869),
    (INF, 1.4466, 1.68893),  # 15
    (INF, 0.0046, None),
    (INF, 0.5566, 1.68893),
    (INF, -0.095176, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4986642A/embodiment-4")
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
