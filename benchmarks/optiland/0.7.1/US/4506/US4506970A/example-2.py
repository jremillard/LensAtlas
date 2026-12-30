"""Zoom lens, 13 elements, 8.711 to 24.779 mm, f/1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 0.44  # no value depends on it

POSITIONS = {  # d5, d10, d12, d26
    1: (1.296, 14.343, 4.35, 7.945954),
    2: (9.511, 9.478, 1.0, 7.94685),
    3: (14.394, 1.245, 4.35, 7.949707),
}


def rows(d5, d10, d12, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (112.03, 2.0, 1.80518),  # 1
        (37.25, 7.52, 1.58913),
        (-76.41, 0.12, None),
        (25.08, 4.51, 1.62299),
        (67.9, d5, None),  # 5
        (-953.36, 0.9, 1.58913),
        (11.47, 3.24, None),
        (-19.41, 0.72, 1.58913),
        (14.17, 2.69, 1.80518),
        (72.77, d10, None),  # 10
        (27.54, 2.68, 1.58913),
        (-107.51, d12, None),
        (INF, 7.0, 1.51633),
        (INF, 0.5, None),
        (INF, 2.5, None),  # 15
        (33.89, 2.24, 1.7725),
        (-8678.08, 0.1, None),
        (21.22, 2.65, 1.7725),
        (-317.31, 1.13, None),
        (-17.76, 5.03, 1.80518),  # 20
        (17.05, 3.86, None),
        (84.74, 5.22, 1.7725),
        (-15.36, 0.07, None),
        (14.31, 4.68, 1.7725),
        (-21.14, 0.6, 1.80518),  # 25
        (67.66, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4506970A/example-2")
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
