"""Magnifying endoscope objective with moving image sensor, example 1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.052  # no value depends on it

POSITIONS = {  # object distance, d13, d17
    1: (13.0, 0.0057, -0.003074967),
    2: (0.814, 0.9768, 0.001188684),
}


def rows(d13, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (INF, 0.1534, 1.57135),  # 1
        (0.3693, 0.1678, None),
        (1.3513, 0.4111, 1.80518),
        (INF, 0.0163, None),
        (INF, 0.5081, 1.48749),  # 5
        (-0.5552, 0.1217, None),
        (INF, 0.5332, 1.53996),
        (-0.5801, 0.1775, 1.80518),
        (-1.498, 1.0311, None),
        (INF, 0.0, None),  # 10
        (3.3494, 0.4558, 1.883),
        (INF, 0.02, None),
        (INF, d13, None),
        (INF, 0.3, 1.51633),
        (INF, 0.25, 1.51633),  # 15
        (INF, 0.0021, None),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6537208B1/example-1")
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
out["image"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
