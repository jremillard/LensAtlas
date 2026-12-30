"""Objective for an image intensifier tube, with barrel distortion, 7 elements, 100 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (70.271, 14.684, 1.7484),  # 1
    (116.87, 37.968, None),
    (-133.776, 5.13, 1.7484),
    (106.926, 5.99, None),
    (1566.026, 9.584, 1.517421),  # 5
    (-108.898, 75.26, None),
    (158.527, 12.472, 1.788309),
    (-1431.138, 5.775, None),
    (76.027, 32.777, 1.788309),
    (-102.083, 4.208, 1.805182),  # 10
    (231.409, 5.99, None),
    (INF, 56.891, 1.805182),
    (INF, 0.737, None),
    (79.992, 5.775, 1.62049),
    (53.64, 8.885, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4178075A/example-4")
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
