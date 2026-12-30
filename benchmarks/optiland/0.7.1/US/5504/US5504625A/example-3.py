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
    1: (INF, 1.5, 50.0, 47.45),
    2: (3898.2, 1.5, 53.5, 43.95),
    3: (1898.2, 1.5, 56.99, 40.46),
    4: (INF, 25.2, 21.3, 52.45),
    5: (3787.2, 25.2, 29.21, 44.55),
    6: (1787.1, 25.2, 37.04, 36.71),
}


def rows(d3, d10, d12):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (64.017, 15.0, 1.51633),  # 1
        (-76.455, 2.5, 1.62004),
        (-668.136, d3, None),
        (1553.364, 1.45, 1.7725),
        (28.808, 5.52, None),  # 5
        (-80.704, 1.2, 1.7725),
        (36.592, 4.0, 1.80518),
        (157.547, 14.22, None),
        (115.942, 6.0, 1.48749),
        (-51.241, d10, None),  # 10
        (572.315, 3.0, 1.51633),
        (-194.478, d12, None),
        (164.724, 2.5, 1.72825),
        (53.942, 2.39, None),
        (58.519, 13.2, 1.51633),  # 15
        (-78.439, 170.0, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5504625A/example-3")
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
