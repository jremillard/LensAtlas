"""Zoom projection lens F/5.6, 80 to 120 mm. Optiland 0.7.1.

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

POSITIONS = {  # object distance, d3, d10, d12
    1: (INF, 1.5, 46.05, 53.31),
    2: (3901.7, 1.5, 49.0, 50.35),
    3: (1901.3, 1.5, 51.95, 47.4),
    4: (INF, 23.35, 19.77, 57.74),
    5: (3794.9, 23.35, 26.43, 51.07),
    6: (1794.6, 23.35, 33.06, 44.44),
}


def rows(d3, d10, d12):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (62.459, 14.2, 1.51633),  # 1
        (-73.64, 2.5, 1.62004),
        (-438.885, d3, None),
        (-501.766, 1.45, 1.7725),
        (26.501, 14.63, None),  # 5
        (-72.655, 1.2, 1.7725),
        (36.88, 3.0, 1.80518),
        (134.963, 6.0, None),
        (97.117, 4.8, 1.48749),
        (-35.839, d10, None),  # 10
        (735.532, 3.0, 1.51633),
        (-150.572, d12, None),
        (199.033, 2.5, 1.72825),
        (54.722, 2.36, None),
        (59.385, 13.5, 1.51633),  # 15
        (-73.52, 170.0, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5504625A/example-1")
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
out["m_2"] = magnification(lens)
out["bf_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_3"] = magnification(lens)
out["bf_3"] = focus(lens)
distance, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
distance, *spaces = POSITIONS[5]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_5"] = magnification(lens)
out["bf_5"] = focus(lens)
distance, *spaces = POSITIONS[6]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_6"] = magnification(lens)
out["bf_6"] = focus(lens)
print(json.dumps(out))
