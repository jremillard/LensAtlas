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
    (16.94, 5.97, 1.744),  # 1
    (-450.421, 1.168, 1.7552),
    (32.75, 0.5, None),
    (13.584, 2.568, 1.7552),
    (9.554, 3.139, None),  # 5
    (INF, 6.711, None),
    (-7.931, 1.711, 1.7552),
    (-10.252, 0.5, None),
    (-54.387, 1.0, 1.72825),
    (59.696, 5.081, 1.744),  # 10
    (-17.302, 29.478, None),
    (INF, 0.7, 1.51633),
    (INF, 1.285626, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5040884A/embodiment-5")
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
