"""Zoom lens, 11 elements, 38.8 to 110.5 mm, f/4.2 to 8.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8, d10, d16, d22
    1: (1.9829, 3.1351, 3.7777, 14.9653, 10.457121),
    2: (15.169, 5.6468, 1.2661, 1.7792, 51.468701),
}


def rows(d4, d8, d10, d16, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (36.4996, 1.633, 1.80518),  # 1
        (20.0124, 0.628, None),
        (19.8728, 3.893, 1.6228),
        (-287.9579, d4, None),
        (-40.3757, 1.256, 1.77279),  # 5
        (16.5217, 1.005, None),
        (16.5098, 2.135, 1.7552),
        (-106.6373, d8, None),
        (-22.7367, 1.256, 1.77279),
        (-2175.3454, d10, None),  # 10
        (INF, 1.884, None),
        (66.0846, 2.009, 1.62041),
        (-27.267, 0.126, None),
        (45.6746, 3.391, 1.5186),
        (-11.8063, 1.507, 1.80518),  # 15
        (-22.9676, d16, None),
        (-71.1985, 2.888, 1.80518),
        (-22.6322, 0.628, None),
        (-42.6267, 1.507, 1.84042),
        (-147.0292, 4.144, None),  # 20
        (-14.5779, 1.507, 1.77279),
        (-212.5809, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5499141A/example-6")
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
print(json.dumps(out))
