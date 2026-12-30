"""Zoom lens, 15 elements, 72.215 to 146.5 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d12, d15, d27
    1: (3.03, 21.948, 6.18, 38.53549),
    2: (13.83, 14.775, 2.552, 38.53572),
    3: (24.63, 0.218, 6.31, 38.53499),
}


def rows(d5, d12, d15, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (64.228, 1.8, 1.80518),  # 1
        (39.623, 6.0, 1.62299),
        (203.048, 0.1, None),
        (101.015, 3.5, 1.62299),
        (-1280.761, d5, None),  # 5
        (-348.604, 2.5, 1.80518),
        (-111.046, 2.0, None),
        (-160.931, 1.0, 1.6968),
        (53.766, 2.5, None),
        (-44.851, 1.0, 1.6968),  # 10
        (32.489, 2.5, 1.80518),
        (99.412, d12, None),
        (93.728, 3.5, 1.62299),
        (-39.182, 1.0, 1.80518),
        (-70.341, d15, None),  # 15
        (22.869, 3.8, 1.51112),
        (107.93, 0.2, None),
        (30.775, 3.8, 1.51112),
        (155.311, 3.4, None),
        (-282.485, 1.9, 1.71736),  # 20
        (29.142, 15.0, None),
        (51.265, 3.8, 1.54072),
        (-51.175, 2.4, None),
        (-17.964, 1.5, 1.7725),
        (279.981, 1.0, None),  # 25
        (69.907, 4.0, 1.5927),
        (-47.295, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4350416A/embodiment-2")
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
