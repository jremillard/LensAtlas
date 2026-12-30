"""Zoom lens, 8 elements, 39 to 84.99 mm, f/3.4 to 7.4. Optiland 0.7.1.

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

POSITIONS = {  # d6, d9, d15
    1: (4.1, 11.75, 9.956816),
    2: (4.37, 6.99, 24.090634),
    3: (4.05, 2.9, 50.579915),
}


def rows(d6, d9, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (22.04, 2.23, 1.51823),  # 1
        (54.782, 1.99, None),
        (-21.093, 1.1, 1.834),
        (-332.395, 0.35, None),
        (-63.884, 6.8, 1.71736),  # 5
        (-21.866, d6, None),
        (25.575, 4.56, 1.48749),
        (-12.175, 2.5, 1.80518),
        (-20.758, d9, None),
        (-58.599, 3.01, 1.80518),  # 10
        (-18.7, 1.31, None),
        (-21.404, 1.3, 1.834),
        (-98.845, 3.62, None),
        (-13.191, 1.4, 1.7725),
        (-51.714, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4984877A/example-1")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
