"""Zoom projection lens for three panels, 28.7-37.3 mm, F/1.7-2, table 1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d12, d14, d17, d22
    1: (13.05, 6.49, 1.28, 5.75, 0.5),
    2: (5.98, 6.51, 1.87, 6.08, 6.62),
    3: (0.65, 6.83, 2.56, 5.85, 11.17),
}


def rows(d8, d12, d14, d17, d22):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (236.89, 3.63, 1.51633),  # 1
        (-121.47, 0.2, None),
        (120.213, 1.6, 1.60311),
        (29.385, 7.5, None),
        (-41.923, 1.35, 1.51823),  # 5
        (41.922, 6.08, None),
        (90.81, 3.0, 1.834),
        (-194.97, d8, None),
        (52.2, 4.3, 1.79952),
        (-67.5, 0.79, None),  # 10
        (-42.972, 1.1, 1.84666),
        (-84.703, d12, None),
        (40.775, 5.61, 1.6968),
        (-74.567, d14, None),
        (INF, 4.3, None),  # 15
        (-78.041, 0.95, 1.51742),
        (22.227, d17, None),
        (-17.501, 1.2, 1.80518),
        (39.858, 5.88, 1.63854),
        (-23.92, 0.2, None),  # 20
        (-76.258, 2.87, 1.834),
        (-32.382, d22, None),
        (55.523, 4.3, 1.8061),
        (-276.575, 3.0, None),
        (INF, 35.0, 1.62299),  # 25
        (INF, 0.2, None),
        (91.626, 2.0, 1.834),
        (INF, 5.856912, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6942347B2/example-1")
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
