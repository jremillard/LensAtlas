"""Projection lens for a cathode ray tube, 100 mm F/1.4, example 2. Optiland 0.7.1.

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
    1: (1844.745, 7.5, 12.96),
    2: (2357.665, 6.98, 12.73),
    3: (4237.87, 6.57, 10.94),
}


def rows(d4, d8):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (190.69, 6.08, 1.66152),  # 1
        (-491.75, 0.33, None),
        (64.97, 11.5, 1.60548),
        (244.23, d4, None),
        (-432.99, 3.49, 1.69417),  # 5
        (66.21, 37.15, None),
        (88.81, 23.8, 1.60548),
        (-175.8, d8, None),
        (122.6, 14.28, 1.51825),
        (528.7, 29.82, None),  # 10
        (-51.01, 4.24, 1.73429),
        (INF, 0.72, None),
        (INF, 10.0, 1.54212),
        (INF, 0.0, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4776682A/example-2")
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
