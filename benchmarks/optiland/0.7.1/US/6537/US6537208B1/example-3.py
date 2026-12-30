"""Magnifying endoscope objective with moving image sensor, example 3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.053  # no value depends on it

POSITIONS = {  # object distance, d10, d15
    1: (7.326, 0.2031, -0.007060263),
    2: (0.814, 1.3757, -0.02359029),
}


def rows(d10, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (INF, 0.1534, 1.57135),  # 1
        (0.3578, 0.1678, None),
        (1.8555, 0.4111, 1.80518),
        (INF, 0.0163, None),
        (INF, 0.5081, 1.48749),  # 5
        (-0.5889, 0.1217, None),
        (INF, 0.5332, 1.53996),
        (-0.5918, 0.1775, 1.80518),
        (-1.1384, 0.0, None),
        (INF, d10, None),  # 10
        (INF, 0.01, None),
        (INF, 2.0, 1.51633),
        (INF, 0.5672, 1.51633),
        (INF, 0.0, None),
        (INF, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6537208B1/example-3")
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
