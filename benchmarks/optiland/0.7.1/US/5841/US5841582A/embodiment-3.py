"""Zoom lens for photographic printers, 11 elements, 34.64 to 133.26 mm, f/6.2 to 8. Optiland 0.7.1.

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
    1: (421.998, 1.768, 69.324, 6.562, 65.89202),
    2: (427.205, 9.487, 30.033, 5.291, 93.5031),
    3: (395.823, 14.162, 6.672, 1.943, 146.5655),
}


def rows(d5, d12, d15, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (111.451, 2.5, 1.80518),  # 1
        (49.202, 13.76, 1.48749),
        (-197.074, 0.3, None),
        (45.479, 10.0, 1.6228),
        (3204.041, d5, None),  # 5
        (9838.129, 1.5, 1.618),
        (25.312, 6.65, None),
        (-58.035, 1.68, 1.80235),
        (58.17, 3.97, None),
        (50.294, 6.78, 1.71736),  # 10
        (-29.071, 1.25, 1.80235),
        (526.807, d12, None),
        (-35.781, 1.25, 1.65016),
        (127.478, 3.75, 1.71736),
        (-47.741, d15, None),  # 15
        (44.397, 4.55, 1.62588),
        (-117.249, 8.33, None),
        (-57.051, 1.5, 1.7495),
        (22.966, 8.75, 1.497),
        (-22.893, 3.1, None),  # 20
        (-17.401, 1.63, 1.801),
        (-32.212, 0.5, None),
        (-125.51, 8.0, 1.54072),
        (-23.408, 0.0, None),
        (INF, 45.0, 1.51633),  # 25
        (INF, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5841582A/embodiment-3")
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
