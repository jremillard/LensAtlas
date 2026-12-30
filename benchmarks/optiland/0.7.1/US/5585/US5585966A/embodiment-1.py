"""Zoom lens, 13 elements, 72.17 to 290.05 mm, f/4.17 to 5.66. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d12, d15, d23
    1: (3.34305, 29.81407, 30.25171, 53.016093),
    2: (58.70305, 3.00407, 1.69171, 81.595424),
}


def rows(d6, d12, d15, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (137.3059, 4.9, 1.48749),  # 1
        (INF, 0.1, None),
        (110.7182, 7.93, 1.49782),
        (-152.3206, 0.98, None),
        (-164.7363, 2.5, 1.80518),  # 5
        (-1185.619, d6, None),
        (530.3661, 4.83, 1.80518),
        (-35.4781, 1.5, 1.6968),
        (49.9005, 3.45, None),
        (-43.1901, 2.66, 1.71736),  # 10
        (-30.1353, 1.5, 1.7725),
        (212.1666, d12, None),
        (94.3757, 6.97, 1.58913),
        (-27.0236, 1.5, 1.80518),
        (-55.2273, d15, None),  # 15
        (30.401, 4.93, 1.49782),
        (166.5003, 26.61, None),
        (47.7833, 4.3, 1.59507),
        (-99.092, 1.89, None),
        (-31.882, 1.5, 1.834),  # 20
        (31.8903, 1.86, None),
        (36.24, 5.25, 1.6727),
        (-261.8493, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5585966A/embodiment-1")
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
