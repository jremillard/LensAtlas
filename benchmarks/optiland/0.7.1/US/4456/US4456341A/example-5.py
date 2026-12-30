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
    1: (1.65, 26.47, 11.27, 37.704551),
    2: (20.86, 15.44, 3.09, 37.707128),
    3: (31.98, 2.03, 5.38, 37.718582),
}


def rows(d5, d10, d13, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (134.51, 3.5, 1.53113),  # 1
        (-1799.77, 0.15, None),
        (88.29, 2.4, 1.80518),
        (52.93, 6.5, 1.618),
        (917.45, d5, None),  # 5
        (364.88, 4.2, 1.80518),
        (-49.6, 1.5, 1.6425),
        (42.1, 3.16, None),
        (-42.38, 1.5, 1.713),
        (760.43, d10, None),  # 10
        (205.76, 5.1, 1.54771),
        (-32.28, 1.5, 1.80518),
        (-50.7, d13, None),
        (30.19, 3.3, 1.54771),
        (73.78, 0.15, None),  # 15
        (34.08, 2.4, 1.51633),
        (78.31, 4.23, None),
        (423.61, 1.94, 1.80518),
        (78.97, 33.58, None),
        (-16.59, 1.6, 1.6134),  # 20
        (-30.56, 0.15, None),
        (91.0, 3.3, 1.6727),
        (-127.25, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4456341A/example-5")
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
