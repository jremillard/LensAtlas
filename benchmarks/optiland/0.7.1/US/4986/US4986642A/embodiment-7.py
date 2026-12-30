"""Endoscope objective, 6 elements, 1 mm, f/8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 0.1124, 1.883),  # 1
    (0.3826, 0.1566, None),
    (0.7213, 0.3147, 1.72825),
    (-0.5618, 0.0899, 1.72916),
    (1.729, 0.2885, None),  # 5
    (INF, 0.0225, None),
    (1.9806, 0.1798, 1.51633),
    (-0.621, 0.0225, None),
    (1.4344, 0.2247, 1.51633),
    (-0.8141, 0.0718, None),  # 10
    (-0.5977, 0.1124, 1.84666),
    (-2.1423, 0.2247, None),
    (INF, 0.6742, 1.51633),
    (INF, 1.9101, 1.68893),
    (INF, 0.1348, 1.51633),  # 15
    (INF, -0.153791, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4986642A/embodiment-7")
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
