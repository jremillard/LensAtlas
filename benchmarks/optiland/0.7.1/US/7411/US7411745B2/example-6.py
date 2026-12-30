"""Telephoto lens, 13 elements, 195 mm, f/1.84. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 17
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d11, d16, d23
    1: (INF, 4.2055, 13.1103, 57.876667),
    2: (1681.4, 13.3625, 3.9533, 57.779367),
}


def rows(d11, d16, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (139.937, 14.0, 1.44679),  # 1
        (-1455.324, 0.3, None),
        (130.503, 18.0, 1.44679),
        (-317.488, 4.0, 1.5168),
        (184.98, 0.3, None),  # 5
        (88.964, 16.0, 1.44679),
        (-1042.781, 4.0, 1.5168),
        (171.068, 27.0, None),
        (69.668, 3.0, 1.61266),
        (33.038, 17.0, 1.49782),  # 10
        (215.342, d11, None),
        (112.059, 3.0, 1.67025),
        (49.241, 9.0, None),
        (-98.743, 6.0, 1.80454),
        (-38.09, 3.0, 1.64),  # 15
        (52.817, d16, None),
        (INF, 1.2, None),
        (97.182, 5.0, 1.77279),
        (-115.042, 3.5, None),
        (-40.783, 3.0, 1.75692),  # 20
        (-85.521, 5.0, None),
        (-459.644, 5.0, 1.64),
        (-51.425, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7411745B2/example-6")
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
print(json.dumps(out))
