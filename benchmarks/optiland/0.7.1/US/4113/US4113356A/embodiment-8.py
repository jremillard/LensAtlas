"""Zoom lens, 19 elements, 16 to 192 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.8  # no value depends on it

POSITIONS = {  # d8, d16, d19, d34
    1: (1.83, 67.7, 2.09, 36.62873),
    2: (44.55, 14.17, 12.9, 36.624952),
    3: (65.33, 4.19, 2.09, 36.642365),
}


def rows(d8, d16, d19, d34):
    """Surfaces 1 to 34: radius, thickness, index."""
    return [
        (198.376, 12.0, 1.48749),  # 1
        (-287.314, 0.2, None),
        (147.755, 10.5, 1.48749),
        (-1063.576, 3.5, None),
        (-282.101, 3.5, 1.78472),  # 5
        (427.025, 0.2, None),
        (91.68, 13.0, 1.48749),
        (-3639.316, d8, None),
        (-125.825, 3.5, 1.7725),
        (-71.164, 1.5, 1.63854),  # 10
        (37.679, 3.0, None),
        (258.079, 1.0, 1.63854),
        (28.396, 5.5, None),
        (-75.138, 1.0, 1.51633),
        (24.01, 4.0, 1.78472),  # 15
        (88.891, d16, None),
        (-36.025, 1.1, 1.51823),
        (29.786, 2.8, 1.54072),
        (-930.498, d19, None),
        (238.319, 3.2, 1.48749),  # 20
        (-50.267, 0.2, None),
        (79.743, 2.8, 1.48749),
        (-247.922, 2.306, None),
        (88.429, 3.0, 1.47069),
        (-1561.103, 0.4, None),  # 25
        (33.434, 3.0, 1.47069),
        (-54.093, 2.0, 1.8061),
        (133.818, 24.0, None),
        (85.928, 2.0, 1.80518),
        (32.968, 3.0, None),  # 30
        (151.108, 6.0, 1.47069),
        (-43.475, 0.3, None),
        (33.261, 6.0, 1.47069),
        (-2969.684, d34, None),  # 34
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4113356A/embodiment-8")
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
