"""Tele zoom with fixed rear part, 103 to 194.7 mm, F/4.5, example 1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 17
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d21
    1: (1.51, 19.37, 50.087545),
    2: (28.03, 10.35, 50.090921),
    3: (41.22, 1.87, 50.089808),
}


def rows(d5, d10, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (140.59, 2.1, 1.80518),  # 1
        (56.29, 6.5, 1.62606),
        (393.07, 0.15, None),
        (107.1, 4.0, 1.51633),
        (-299.45, d5, None),  # 5
        (238.52, 1.8, 1.60311),
        (52.34, 3.8, None),
        (-54.99, 1.8, 1.6968),
        (35.61, 4.0, 1.80518),
        (153.44, d10, None),  # 10
        (51.17, 7.0, 1.56873),
        (-56.24, 0.15, None),
        (56.1, 4.0, 1.6968),
        (-2639.45, 1.3, None),
        (-66.71, 1.8, 1.84666),  # 15
        (527.59, 2.0, None),
        (INF, 57.9, None),
        (-22.68, 1.6, 1.57135),
        (-68.45, 0.15, None),
        (-339.24, 4.98, 1.744),  # 20
        (-46.87, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4478496A/example-1")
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
