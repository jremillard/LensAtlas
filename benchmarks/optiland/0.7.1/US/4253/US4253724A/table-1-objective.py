"""Collimator for a laser recorder, 4 elements, 10 mm, NA 0.47. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.8  # um
STOP = 1  # not given in the patent
EPD = 0.5  # no value depends on it

ROWS = [  # radius, thickness, index
    (-31.684, 4.21, 1.50993),  # 1
    (-174.442, 54.4, None),
    (60.154, 8.42, 1.79154),
    (-34.884, 3.75, None),
    (-16.316, 5.37, 1.50993),  # 5
    (-36.505, 1.94, None),
    (12.905, 4.46, 1.79154),
    (73.011, 11.95614, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4253724A/table-1-objective")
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
