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
    1: (INF, 50.807, 26.1738, 3.2798),
    2: (214.52, 27.7489, 18.4878, 34.024),
    3: (139.55, 3.1652, 14.2634, 62.832),
}


def rows(d2, d8, d13):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (INF, 10.0, 1.5168),  # 1
        (INF, d2, None),
        (89.823, 5.0, 1.6935),
        (-707.62, 0.7, None),
        (34.111, 6.0, 1.6935),  # 5
        (88.402, 1.9, None),
        (213.408, 1.8, 1.69895),
        (29.951, d8, None),
        (-31.034, 1.8, 1.61293),
        (-1000.0, 7.0, 1.79668),  # 10
        (-40.625, 0.5, None),
        (146.003, 4.5, 1.6935),
        (-148.202, d13, None),
        (240.705, 4.0, 1.69895),
        (-71.725, 6.3, None),  # 15
        (-52.83, 2.0, 1.80454),
        (44.789, 6.8, None),
        (46.213, 5.0, 1.57501),
        (395.564, 40.648533, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5519540A/embodiment-5")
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
