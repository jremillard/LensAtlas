"""Zoom lens, 13 elements, 71 to 149.16 mm, f/4. Optiland 0.7.1.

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

POSITIONS = {  # d5, d10, d13, d23
    1: (1.76, 25.13, 11.27, 37.787923),
    2: (20.98, 14.09, 3.09, 37.785183),
    3: (32.09, 0.69, 5.38, 37.7874),
}


def rows(d5, d10, d13, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (120.96, 3.5, 1.53113),  # 1
        (-1101.36, 0.15, None),
        (92.29, 2.0, 1.80518),
        (53.74, 5.8, 1.6425),
        (635.68, d5, None),  # 5
        (-189.11, 1.5, 1.6968),
        (40.83, 4.46, None),
        (-49.76, 1.5, 1.51633),
        (45.43, 3.3, 1.80518),
        (341.04, d10, None),  # 10
        (123.52, 5.1, 1.50137),
        (-30.68, 1.5, 1.80518),
        (-50.03, d13, None),
        (31.46, 3.8, 1.49831),
        (156.08, 0.15, None),  # 15
        (39.71, 2.5, 1.49831),
        (78.7, 1.72, None),
        (246.09, 1.5, 1.80518),
        (79.68, 38.64, None),
        (-17.49, 1.6, 1.66672),  # 20
        (-35.84, 0.15, None),
        (98.5, 3.3, 1.59551),
        (-99.39, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4456341A/example-4")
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
