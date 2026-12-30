"""Endoscope objective, 4 elements, 1 mm, f/3.87. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 0.5072, 1.883),  # 1
    (0.6938, 0.6135, None),
    (INF, 0.6763, 1.52287),
    (INF, 0.1655, None),
    (5.1647, 0.9875, 1.72916),  # 5
    (-1.8356, 0.1836, None),
    (INF, 1.0482, 1.52),
    (INF, 0.6401, None),
    (2.2962, 1.3483, 1.60311),
    (-1.3264, 0.4923, 1.84666),  # 10
    (-4.087, 0.5072, None),
    (INF, 1.6907, 1.51633),
    (INF, -0.031123, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5175650A/embodiment-10")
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
