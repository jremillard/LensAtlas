"""Zoom lens, 12 elements, 76 to 146 mm, f/3.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d5, d10, d13, d22
    1: (INF, 2.217, 22.285, 8.172, 53.32772),
    2: (3754.4, 5.12, 22.285, 8.172, 53.32774),
    3: (INF, 27.662, 0.601, 4.412, 53.32704),
    4: (7508.2, 29.094, 0.601, 4.412, 53.32706),
}


def rows(d5, d10, d13, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (110.8822, 6.5, 1.617),  # 1
        (-112.4859, 2.5, 1.80518),
        (-519.9799, 0.2, None),
        (119.6558, 4.0, 1.48749),
        (-1448.6721, d5, None),  # 5
        (-143.9423, 4.0, 1.80518),
        (-41.9617, 1.7, 1.48749),
        (52.6514, 4.4, None),
        (-40.4673, 1.4, 1.617),
        (134.6846, d10, None),  # 10
        (123.8962, 6.5, 1.50378),
        (-25.5701, 2.0, 1.69895),
        (-51.8687, d13, None),
        (INF, 1.5, None),
        (23.9862, 6.7, 1.48749),  # 15
        (2509.3471, 0.7, None),
        (475.6668, 2.1369, 1.834),
        (84.9005, 20.1619, None),
        (73.949, 3.2, 1.8044),
        (-502.5539, 3.7, None),  # 20
        (-20.0936, 2.0, 1.7725),
        (-37.3404, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4582399A/embodiment-4")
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
lens = build(table)
out["f_1"] = focal_length(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
distance, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_4"] = magnification(lens)
print(json.dumps(out))
