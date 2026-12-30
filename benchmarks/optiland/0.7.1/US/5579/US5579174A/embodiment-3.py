"""Endoscope objective, 4 elements, 1.22 mm, f/8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.061  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 0.3, 1.51633),  # 1
    (0.595, 0.09, None),
    (INF, 0.03, None),
    (-13.701, 0.5, 1.72916),
    (-0.493, 0.07, None),  # 5
    (3.641, 0.26, 1.80518),
    (0.715, 0.42, 1.58313),
    (2.073, 0.47, None),
    (INF, 0.6, 1.53),
    (INF, 0.4, 1.54),  # 10
    (INF, 0.005042, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5579174A/embodiment-3")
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
