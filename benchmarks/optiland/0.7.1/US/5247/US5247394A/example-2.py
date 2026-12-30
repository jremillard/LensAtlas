"""Reproduction lens, 8 elements, 81.08 to 79.93 mm, f/5 to 4.92. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d10, d13
    1: (414.6649, 8.13, 54.113369),
    2: (488.1614, 4.708, 54.061233),
    3: (594.9742, 1.276, 54.098047),
}


def rows(d10, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (102.957, 4.5, 1.7432),  # 1
        (540.0, 3.64, None),
        (23.86, 5.69, 1.741),
        (50.0, 4.44, 1.71736),
        (20.325, 24.4, None),  # 5
        (-14.548, 2.0, 1.6668),
        (-43.733, 5.26, 1.7725),
        (-20.16, 0.1, None),
        (INF, 3.79, 1.60717),
        (-65.76, d10, None),  # 10
        (-287.519, 2.48, 1.80518),
        (109.125, 5.94, 1.6727),
        (-109.125, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5247394A/example-2")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
lens = build(table, distance=distance)
out["bf"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
