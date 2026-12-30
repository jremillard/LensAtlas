"""Projection lens for a cathode ray tube, 100 mm F/1.4, example 1. Optiland 0.7.1.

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

POSITIONS = {  # object distance, d4, d8
    1: (1818.814, 7.44, 12.48),
    2: (2330.762, 6.61, 12.19),
    3: (4156.567, 6.03, 10.68),
}


def rows(d4, d8):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (76.04, 7.84, 1.66152),  # 1
        (278.87, 0.32, None),
        (89.44, 9.71, 1.60548),
        (1026.64, d4, None),
        (-202.69, 3.45, 1.69417),  # 5
        (51.35, 25.75, None),
        (92.65, 22.77, 1.60548),
        (-177.09, d8, None),
        (119.31, 23.64, 1.51825),
        (-112.02, 30.66, None),  # 10
        (-47.37, 4.19, 1.73429),
        (INF, 6.62, None),
        (INF, 12.7, 1.54212),
        (INF, 0.0, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4776682A/example-1")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_1"] = magnification(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_3"] = magnification(lens)
print(json.dumps(out))
