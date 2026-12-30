"""Zoom lens, 9 elements, 36 to 68.5 mm, f/4. Optiland 0.7.1.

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

POSITIONS = {  # d6, d16
    1: (43.2, 47.30188),
    2: (19.28, 56.576565),
    3: (2.67, 68.826993),
}


def rows(d6, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (79.644, 1.98, 1.834),  # 1
        (29.666, 5.19, None),
        (139.212, 1.88, 1.834),
        (38.301, 3.66, None),
        (37.608, 6.0, 1.80518),  # 5
        (163.449, d6, None),
        (78.378, 3.99, 1.7725),
        (-40.348, 1.38, 1.84666),
        (-78.774, 0.1, None),
        (29.183, 2.98, 1.7859),  # 10
        (73.835, 3.33, None),
        (-99.675, 8.01, 1.58913),
        (-67.765, 1.1, 1.6727),
        (23.94, 5.0, None),
        (-219.971, 3.29, 1.62041),  # 15
        (-29.373, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4726667A/example-4")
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
