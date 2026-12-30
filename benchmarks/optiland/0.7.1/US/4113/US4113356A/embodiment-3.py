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
    1: (0.23, 72.79, 1.82, 24.99885),
    2: (44.28, 17.48, 13.09, 25.015424),
    3: (65.96, 7.07, 1.82, 25.088081),
}


def rows(d8, d16, d19, d34):
    """Surfaces 1 to 34: radius, thickness, index."""
    return [
        (114.335, 12.0, 1.60311),  # 1
        (736.861, 0.2, None),
        (196.827, 3.0, 1.80518),
        (83.472, 3.5, None),
        (106.493, 12.0, 1.60311),  # 5
        (570.408, 0.2, None),
        (96.66, 10.2, 1.60311),
        (430.98, d8, None),
        (204.944, 6.2, 1.80518),
        (-71.74, 1.5, 1.6516),  # 10
        (36.157, 5.0, None),
        (-148.933, 2.5, 1.80518),
        (-60.792, 1.2, 1.6516),
        (59.571, 4.5, None),
        (-33.54, 1.2, 1.62041),  # 15
        (INF, d16, None),
        (-38.929, 0.8, 1.55963),
        (39.004, 2.4, 1.54814),
        (-302.206, d19, None),
        (165.358, 2.8, 1.51633),  # 20
        (-65.321, 0.2, None),
        (75.611, 2.5, 1.51633),
        (-247.013, 0.419, None),
        (217.139, 2.5, 1.51633),
        (-386.134, 0.2, None),  # 25
        (26.829, 13.0, 1.51454),
        (-27.152, 1.8, 1.7552),
        (-124.632, 10.8, None),
        (93.905, 1.8, 1.7552),
        (16.829, 9.5, None),  # 30
        (69.605, 3.0, 1.54814),
        (-346.516, 0.2, None),
        (28.706, 5.0, 1.54814),
        (-87.603, d34, None),  # 34
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4113356A/embodiment-3")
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
