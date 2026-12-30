"""Reproduction lens, 6 elements, 43 mm, f/3.5. Optiland 0.7.1.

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
    (16.625, 5.849, 1.744),  # 1
    (-956.545, 1.034, 1.7552),
    (32.025, 0.5, None),
    (13.573, 2.514, 1.7552),
    (9.513, 3.11, None),  # 5
    (INF, 6.749, None),
    (-7.807, 1.625, 1.7552),
    (-10.044, 0.5, None),
    (-50.661, 1.0, 1.72825),
    (63.772, 5.075, 1.744),  # 10
    (-16.985, 29.761, None),
    (INF, 0.7, 1.51633),
    (INF, 1.291512, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5040884A/embodiment-7")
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
