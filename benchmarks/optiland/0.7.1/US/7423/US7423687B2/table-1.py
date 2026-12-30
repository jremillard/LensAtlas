"""Zoom lens, 20 elements, 11.28 to 169.21 mm, f/1.6 to 1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 21
EPD = 0.56  # no value depends on it

POSITIONS = {  # d6, d13, d20, d37
    1: (1.68, 110.05, 2.05, 5.996602),
    2: (71.22, 2.07, 40.49, 6.00377),
}


def rows(d6, d13, d20, d37):
    """Surfaces 1 to 37: radius, thickness, index."""
    return [
        (201.367, 3.09, 1.68893),  # 1
        (79.603, 1.65, None),
        (81.681, 18.99, 1.48749),
        (-434.228, 0.21, None),
        (79.677, 14.09, 1.51633),  # 5
        (581.252, d6, None),
        (70.957, 1.65, 1.7725),
        (29.208, 6.76, None),
        (-2104.508, 1.51, 1.7725),
        (59.821, 8.57, None),  # 10
        (-32.422, 1.51, 1.7725),
        (345.764, 4.32, 1.92286),
        (-65.282, d13, None),
        (-535.129, 6.13, 1.48749),
        (-50.924, 0.21, None),  # 15
        (263.617, 8.55, 1.64),
        (-47.422, 1.65, 1.80518),
        (-147.421, 0.21, None),
        (53.825, 7.03, 1.48749),
        (-646.25, d20, None),  # 20
        (INF, 5.99, None),
        (-32.115, 0.96, 1.6516),
        (34.056, 2.12, 1.69895),
        (48.73, 8.83, None),
        (-28.631, 1.03, 1.64),  # 25
        (-363.738, 5.73, 1.68893),
        (-25.491, 26.0, None),
        (178.578, 6.86, 1.48749),
        (-30.144, 1.51, 1.7552),
        (-38.17, 1.99, None),  # 30
        (134.974, 1.31, 1.7552),
        (27.786, 5.89, 1.51118),
        (-226.031, 0.19, None),
        (36.742, 3.6, 1.48749),
        (163.132, 5.7, None),  # 35
        (INF, 47.57, 1.51633),
        (INF, d37, None),  # 37
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7423687B2/table-1")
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
print(json.dumps(out))
