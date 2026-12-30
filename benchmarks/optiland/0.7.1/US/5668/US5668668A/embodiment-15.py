"""Zoom lens, 9 elements, 29.02 to 53.93 mm, f/3.97 to 5.76. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d12, d18
    1: (23.69493, 6.76153, 38.57567),
    2: (9.80393, 6.89333, 47.78906),
    3: (0.99703, 5.20253, 58.67398),
}


def rows(d6, d12, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (37.2114, 1.5, 1.67025),  # 1
        (17.5647, 9.0, None),
        (219.3762, 1.5, 1.76684),
        (23.9348, 1.5, None),
        (23.203, 3.9, 1.7495),  # 5
        (85.5901, d6, None),
        (35.699, 3.8, 1.64),
        (-57.4167, 1.0, 1.80518),
        (-86.7285, 1.0, None),
        (27.4452, 1.5, 1.79504),  # 10
        (19.8264, 2.0, None),
        (INF, d12, None),
        (17.9894, 3.5, 1.7495),
        (-51.6005, 1.0, None),
        (-28.8329, 4.8, 1.79504),  # 15
        (18.9279, 1.3, None),
        (-69.9586, 3.6, 1.56883),
        (-17.4637, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5668668A/embodiment-15")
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
