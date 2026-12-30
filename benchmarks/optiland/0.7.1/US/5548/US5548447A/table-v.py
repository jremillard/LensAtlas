"""Telephoto lens, 7 elements, 100 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (33.113, 6.8, 1.7859),  # 1
    (60.003, 0.24, None),
    (30.331, 4.56, 1.79952),
    (37.438, 0.81, None),
    (50.937, 1.62, 1.80518),  # 5
    (22.221, 2.85, None),
    (59.388, 3.12, 1.834),
    (105.516, 13.35, None),
    (-90.463, 8.6, 1.834),
    (-51.233, 2.09, None),  # 10
    (-28.663, 4.41, 1.71736),
    (1164.4, 0.0, None),
    (1164.4, 9.73, 1.834),
    (-40.562, 62.627126, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5548447A/table-v")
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
