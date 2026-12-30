"""Projection lens, 5 elements, 1 mm, f/4. Optiland 0.7.1.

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
    (INF, 0.0, None),  # 1
    (0.208, 0.07, 1.51112),
    (1.594, 0.012, None),
    (-0.97, 0.117, 1.76182),
    (-1.852, 0.061, None),  # 5
    (0.897, 0.07, 1.61762),
    (-0.897, 0.053, None),
    (-0.158, 0.028, 1.7569),
    (2.206, 0.135, None),
    (1.917, 0.145, 1.7545),  # 10
    (-0.6, 0.2764103, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4790638A/table-1")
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
