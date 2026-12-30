"""Zoom lens, 8 elements, 36 to 68 mm, f/3.5 to 4.5. Optiland 0.7.1.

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

POSITIONS = {  # d6, d14, d16
    1: (35.042, 2.28, 37.800016),
    2: (1.5, 19.266, 37.798074),
}


def rows(d6, d14, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (115.87, 1.65, 1.834),  # 1
        (26.538, 2.202, None),
        (39.33, 1.53, 1.7725),
        (26.57, 2.752, None),
        (26.597, 4.463, 1.80518),  # 5
        (56.948, d6, None),
        (30.766, 3.035, 1.713),
        (-118.528, 2.7, None),
        (20.453, 2.839, 1.72),
        (181.433, 0.534, None),  # 10
        (-92.385, 4.194, 1.80518),
        (16.051, 5.49, None),
        (-55.592, 2.044, 1.68893),
        (-23.455, d14, None),
        (-500.003, 1.5, 1.51633),  # 15
        (500.003, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4726665A/example-1")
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
