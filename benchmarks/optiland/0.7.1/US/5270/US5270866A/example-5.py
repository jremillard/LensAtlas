"""Zoom lens, 9 elements, 100 to 188.9 mm, f/4.1 to 5.8. Optiland 0.7.1.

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

POSITIONS = {  # d6, d14, d18
    1: (51.64, 24.41, 60.419573),
    2: (26.12, 13.87, 96.455268),
    3: (2.13, 24.63, 109.654938),
}


def rows(d6, d14, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (63.88, 4.72, 1.744),  # 1
        (37.82, 14.15, None),
        (-351.29, 3.61, 1.744),
        (125.28, 1.58, None),
        (62.2, 7.58, 1.72825),  # 5
        (195.62, d6, None),
        (53.59, 8.42, 1.60311),
        (-483.42, 5.56, None),
        (41.84, 10.0, 1.51633),
        (217.79, 1.76, None),  # 10
        (-153.24, 9.07, 1.80518),
        (38.84, 2.68, None),
        (148.32, 5.56, 1.72825),
        (-84.29, d14, None),
        (-281.49, 9.88, 1.6398),  # 15
        (-68.06, 3.89, None),
        (-54.06, 4.17, 1.60311),
        (-5803.5, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5270866A/example-5")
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
