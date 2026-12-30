"""Zoom lens, 10 elements, 38.815 to 110.516 mm, f/4 to 8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d7, d13, d19
    1: (2.1349, 5.0233, 12.5581, 11.75616),
    2: (9.6698, 3.1395, 6.907, 26.29427),
    3: (17.2047, 1.2558, 1.2558, 53.64148),
}


def rows(d3, d7, d13, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (30.1982, 3.893, 1.5186),  # 1
        (-113.3634, 1.381, 1.86074),
        (7506.208, d3, None),
        (-23.7196, 1.256, 1.7481),
        (21.8789, 1.005, None),  # 5
        (22.7657, 1.758, 1.86074),
        (76.8698, d7, None),
        (INF, 1.884, None),
        (44.3102, 1.884, 1.5186),
        (-31.3119, 0.126, None),  # 10
        (46.5835, 3.014, 1.5168),
        (-11.7664, 1.256, 1.80518),
        (-21.7079, d13, None),
        (-48.5717, 2.888, 1.80518),
        (-21.3746, 0.628, None),  # 15
        (-61.7549, 1.381, 1.84042),
        (-760.9659, 4.395, None),
        (-13.1379, 1.507, 1.77279),
        (-88.9699, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5606460A/embodiment-3")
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
