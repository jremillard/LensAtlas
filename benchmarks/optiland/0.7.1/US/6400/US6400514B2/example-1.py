"""Endoscope objective with adjustable field curvature, example 1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.062  # no value depends on it

POSITIONS = {  # object distance, d4, d7, d10
    1: (13.0, 0.8, 0.8, 0.8266),
    2: (4.0, 0.4, 0.619, 1.4076),
    3: (4.0, 0.7, 0.558, 1.1686),
    4: (4.0, 1.0, 0.435, 0.9916),
}


def rows(d4, d7, d10):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (INF, 0.4, 1.883),  # 1
        (1.175, 0.42, None),
        (4.059, 1.18, 1.80518),
        (INF, d4, None),
        (INF, 0.04, None),  # 5
        (INF, 1.2, 1.71301),
        (-2.128, d7, None),
        (INF, 0.4, 1.80518),
        (2.784, 1.07, 1.71301),
        (-2.784, d10, None),  # 10
        (INF, 3.0, 1.5592),
        (INF, 0.0, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6400514B2/example-1")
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
