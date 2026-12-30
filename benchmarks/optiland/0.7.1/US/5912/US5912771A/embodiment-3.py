"""Zoom lens, 9 elements, 4.61 to 13.2 mm, f/2.2 to 2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.23  # no value depends on it

POSITIONS = {  # d2, d8, d9, d18, d20
    1: (1.4, 8.05, 5.05, 1.79, -0.006225),
    2: (6.05, 3.4, 3.42, 3.42, -0.009798),
    3: (8.25, 1.2, 0.79, 6.05, -0.008748),
}


def rows(d2, d8, d9, d18, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (16.761, 2.9, 1.48749),  # 1
        (295.051, d2, None),
        (14.358, 1.0, 1.804),
        (4.188, 2.29, None),
        (-12.76, 0.9, 1.7725),  # 5
        (36.751, 0.1, None),
        (10.145, 1.56, 1.84666),
        (58.464, d8, None),
        (INF, d9, None),
        (24.576, 1.67, 1.804),  # 10
        (-14.819, 0.1, None),
        (6.274, 2.81, 1.58913),
        (-10.537, 1.0, 1.84666),
        (13.556, 1.39, None),
        (8.821, 1.0, 1.80518),  # 15
        (4.205, 1.75, None),
        (8.187, 2.04, 1.71736),
        (-21.665, d18, None),
        (INF, 3.14, 1.51633),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5912771A/embodiment-3")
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
