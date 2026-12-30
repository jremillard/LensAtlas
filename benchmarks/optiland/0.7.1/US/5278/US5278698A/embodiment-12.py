"""Zoom projection lens, 7 elements, 80 to 120 mm, f/5.6 to 6.38. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d14
    1: (93.937, 150.114802),
    2: (67.189, 172.209806),
    3: (49.27, 194.390902),
}


def rows(d6, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (-145.917, 3.0, 1.51633),  # 1
        (65.931, 14.894, None),
        (-299.924, 3.0, 1.51633),
        (82.904, 2.0, None),
        (79.9, 4.689, 1.62004),  # 5
        (-704.41, d6, None),
        (131.719, 6.454, 1.51633),
        (-133.267, 0.0, None),
        (47.161, 7.19, 1.62004),
        (389.047, 6.247, None),  # 10
        (-410.889, 2.5, 1.80518),
        (46.799, 32.831, None),
        (307.056, 6.6, 1.51633),
        (-87.926, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5278698A/embodiment-12")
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
