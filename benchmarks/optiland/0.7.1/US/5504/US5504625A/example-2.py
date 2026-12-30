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

POSITIONS = {  # object distance, d3, d9, d11
    1: (INF, 1.5, 42.14, 52.12),
    2: (3886.1, 1.5, 44.95, 49.31),
    3: (1885.9, 1.5, 47.77, 46.48),
    4: (INF, 22.62, 17.65, 55.5),
    5: (3762.9, 22.62, 23.94, 49.2),
    6: (1762.0, 22.62, 30.33, 42.81),
}


def rows(d3, d9, d11):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (64.389, 13.5, 1.51633),  # 1
        (-66.501, 2.5, 1.62004),
        (-301.357, d3, None),
        (-1439.135, 1.45, 1.7725),
        (23.611, 16.07, None),  # 5
        (-43.287, 3.0, 1.7725),
        (-1375.094, 1.34, None),
        (124.961, 5.0, 1.58144),
        (-32.25, d9, None),
        (430.95, 3.0, 1.51633),  # 10
        (-107.424, d11, None),
        (315.124, 2.5, 1.72825),
        (52.146, 2.38, None),
        (57.396, 13.5, 1.51633),
        (-64.371, 150.02, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5504625A/example-2")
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
