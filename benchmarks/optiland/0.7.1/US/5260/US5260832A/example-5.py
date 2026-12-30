"""Lithography lens for 365 nm, NA 0.55, example 5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.365  # um
STOP = 28  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (-160.871, 12.5, 1.53577),  # 1
    (-3042.237, 37.543, 1.68816),
    (-276.972, 1.25, None),
    (924.249, 26.108, 1.70826),
    (-517.336, 1.25, None),  # 5
    (360.906, 27.247, 1.70826),
    (-1284.981, 1.25, None),
    (291.736, 51.175, 1.64177),
    (-123.66, 22.935, 1.64035),
    (75.015, 31.102, None),  # 10
    (-136.141, 12.5, 1.53577),
    (198.932, 1.25, None),
    (156.713, 75.896, 1.69377),
    (-135.199, 4.396, None),
    (-108.356, 12.5, 1.55881),  # 15
    (174.685, 33.885, None),
    (-80.542, 12.5, 1.6664),
    (1057.599, 43.876, 1.53577),
    (-136.636, 1.25, None),
    (-350.875, 26.069, 1.65599),  # 20
    (-195.286, 1.25, None),
    (1984.422, 38.999, 1.60189),
    (-258.154, 1.25, None),
    (361.244, 34.469, 1.67717),
    (-1057.393, 1.25, None),  # 25
    (196.491, 35.213, 1.60763),
    (1206.64, 1.25, None),
    (137.471, 54.194, 1.53577),
    (-609.635, 12.5, 1.67508),
    (90.424, 18.571, None),  # 30
    (11044.575, 12.5, 1.6664),
    (98.328, 12.241, None),
    (592.755, 17.335, 1.70826),
    (-435.824, 1.25, None),
    (95.932, 73.213, 1.6293),  # 35
    (124.19, 1.25, None),
    (58.297, 21.991, 1.57066),
    (INF, 15.0, None),  # 38
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5260832A/example-5")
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
