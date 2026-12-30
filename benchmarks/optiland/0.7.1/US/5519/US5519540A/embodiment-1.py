"""Telephoto lens, 9 elements, 105 mm, f/2.84. Optiland 0.7.1.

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

POSITIONS = {  # object distance, d2, d8, d13
    1: (INF, 53.481, 22.1727, 3.0531),
    2: (216.47, 29.2396, 17.8948, 31.5724),
    3: (140.47, 3.0031, 16.564, 59.1396),
}


def rows(d2, d8, d13):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (INF, 10.0, 1.5168),  # 1
        (INF, d2, None),
        (94.19, 5.0, 1.6935),
        (-519.938, 1.0, None),
        (33.303, 6.5, 1.6935),  # 5
        (93.654, 1.8, None),
        (284.394, 1.8, 1.69895),
        (29.466, d8, None),
        (-33.534, 1.8, 1.61293),
        (-1000.0, 7.0, 1.79668),  # 10
        (-42.558, 0.2, None),
        (131.547, 4.5, 1.6935),
        (-166.76, d13, None),
        (-1273.234, 3.8, 1.71736),
        (-63.687, 6.8, None),  # 15
        (-48.249, 2.0, 1.79631),
        (48.851, 6.8, None),
        (50.175, 5.0, 1.58144),
        (-605.708, 42.065401, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5519540A/embodiment-1")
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
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_3"] = magnification(lens)
print(json.dumps(out))
