"""Endoscope objective with adjustable field curvature, example 2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.075  # no value depends on it

POSITIONS = {  # object distance, d5, d7, d10
    1: (15.0, 0.8, 0.2, 0.8),
    2: (4.0, 0.5, 0.689, 0.611),
    3: (4.0, 0.8, 0.5335, 0.4665),
    4: (4.0, 1.0, 0.445, 0.355),
}


def rows(d5, d7, d10):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (INF, 0.6, 1.883),  # 1
        (0.936, 0.566, None),
        (-35.931, 0.4, 1.80518),
        (1.175, 1.201, 1.8044),
        (-3.212, d5, None),  # 5
        (7.978, 0.603, 1.8044),
        (-2.744, d7, None),
        (3.604, 0.4, 1.804),
        (1.299, 0.24, None),
        (INF, d10, None),  # 10
        (3.874, 1.5, 1.71301),
        (-1.989, 0.45, 1.80518),
        (11.175, 0.1, None),
        (3.333, 1.2, 1.72917),
        (-8.808, 0.88, None),  # 15
        (INF, 2.8, 1.5592),
        (INF, 0.3, 1.51633),
        (INF, 0.0, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6400514B2/example-2")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_3"] = focus(lens)
distance, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_4"] = focus(lens)
print(json.dumps(out))
