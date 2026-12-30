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
    1: (INF, 45.3697, 21.0513, 3.3988),
    2: (209.51, 27.3999, 15.0614, 27.3586),
    3: (132.03, 3.1559, 16.3609, 50.3031),
}


def rows(d2, d8, d13):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (INF, 10.0, 1.5168),  # 1
        (INF, d2, None),
        (79.083, 5.2, 1.6935),
        (-469.898, 0.5, None),
        (34.439, 5.8, 1.717),  # 5
        (89.16, 1.5, None),
        (238.015, 1.8, 1.69895),
        (28.653, d8, None),
        (-28.174, 1.8, 1.62588),
        (-5000.0, 7.0, 1.78797),  # 10
        (-37.123, 0.5, None),
        (144.075, 4.5, 1.6935),
        (-111.214, d13, None),
        (-539.646, 3.5, 1.74077),
        (-64.266, 5.8, None),  # 15
        (-51.846, 2.0, 1.79668),
        (43.104, 9.8, None),
        (49.665, 6.0, 1.53172),
        (-247.379, 42.582413, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5519540A/embodiment-4")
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
