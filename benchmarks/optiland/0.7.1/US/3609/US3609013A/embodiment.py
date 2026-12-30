"""Symmetrical copying lens, 6 elements, 150 mm, f/4.5. Optiland 0.7.1.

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
    (42.7086, 5.7938, 1.717),  # 1
    (302.671, 8.4908, 1.62588),
    (31.306, 2.747, None),
    (44.7014, 3.696, 1.68578),
    (67.3649, 3.5461, None),  # 5
    (INF, 3.5461, None),
    (-67.3649, 3.696, 1.68578),
    (-44.7014, 2.747, None),
    (-31.306, 8.4908, 1.62588),
    (-302.671, 5.7938, 1.717),  # 10
    (-42.7086, 277.9275, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US3609013A/embodiment")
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
