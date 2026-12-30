"""Zoom lens, 10 elements, 8.24 to 23.28 mm, f/2.5 to 2.32. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.41  # no value depends on it

POSITIONS = {  # d5, d11, d12, d20, d22
    1: (0.97, 11.38, 2.98, 1.8, 4.022057),
    2: (7.02, 5.33, 2.52, 2.27, 4.018858),
    3: (10.84, 1.51, 4.24, 0.54, 4.023274),
}


def rows(d5, d11, d12, d20, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (69.504, 1.2, 1.80518),  # 1
        (21.499, 4.2, 1.51633),
        (-74.05, 0.15, None),
        (17.198, 3.0, 1.7725),
        (61.259, d5, None),  # 5
        (-1418.696, 0.8, 1.7725),
        (6.448, 2.41, None),
        (-133.744, 0.8, 1.7725),
        (15.064, 0.15, None),
        (10.396, 1.8, 1.84666),  # 10
        (43.858, d11, None),
        (INF, d12, None),
        (111.454, 2.0, 1.834),
        (-17.483, 0.15, None),
        (6.762, 2.4, 1.60311),  # 15
        (685.757, 0.5, None),
        (-31.604, 2.5, 1.84666),
        (6.23, 0.87, None),
        (15.541, 2.0, 1.7725),
        (-19.653, d20, None),  # 20
        (INF, 6.0, 1.51633),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5103343A/example-2")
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
