"""Zoom lens for photographic printers, 11 elements, 34.63 to 133.41 mm, f/6.2 to 8. Optiland 0.7.1.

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

POSITIONS = {  # object distance, d5, d12, d15, d26
    1: (421.865, 1.65, 69.353, 6.627, 65.48843),
    2: (426.959, 9.42, 30.073, 5.409, 93.0353),
    3: (395.684, 14.077, 6.708, 1.973, 146.2045),
}


def rows(d5, d12, d15, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (109.054, 2.5, 1.80518),  # 1
        (49.767, 13.76, 1.48749),
        (-196.098, 0.3, None),
        (45.891, 10.0, 1.6228),
        (2243.591, d5, None),  # 5
        (INF, 1.5, 1.618),
        (25.224, 6.65, None),
        (-58.166, 1.68, 1.80235),
        (57.792, 3.98, None),
        (50.437, 6.78, 1.71736),  # 10
        (-29.005, 1.25, 1.80235),
        (572.906, d12, None),
        (-35.852, 1.25, 1.65016),
        (128.177, 3.75, 1.71736),
        (-47.547, d15, None),  # 15
        (44.451, 4.55, 1.62588),
        (-117.38, 8.75, None),
        (-56.552, 1.5, 1.7495),
        (22.86, 8.75, 1.497),
        (-22.872, 3.1, None),  # 20
        (-17.391, 1.63, 1.801),
        (-32.257, 0.5, None),
        (-127.432, 8.0, 1.54072),
        (-23.364, 0.0, None),
        (INF, 45.0, 1.51633),  # 25
        (INF, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5841582A/embodiment-2")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
lens = build(table, distance=distance)
out["magnification_1"] = magnification(lens)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
out["bf_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
lens = build(table, distance=distance)
out["magnification_3"] = magnification(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
