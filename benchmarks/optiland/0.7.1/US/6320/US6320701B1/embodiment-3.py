"""Zoom lens, 11 elements, 7.71 to 74.04 mm, f/2.47. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.39  # no value depends on it

POSITIONS = {  # d5, d10, d13, d21, d23
    1: (2.87, 28.42, 4.13, 3.49, 6.128564),
    2: (29.32, 1.97, 7.61, 0.0, 6.13234),
}


def rows(d5, d10, d13, d21, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (76.549, 2.41, 1.84665),  # 1
        (37.797, 8.32, 1.71299),
        (-341.777, 0.19, None),
        (34.746, 4.87, 1.62041),
        (84.466, d5, None),  # 5
        (-296.681, 0.94, 1.834),
        (10.239, 4.14, None),
        (-50.201, 1.28, 1.51823),
        (10.519, 3.28, 1.84665),
        (32.616, d10, None),  # 10
        (INF, 1.73, None),
        (18.287, 2.24, 1.74399),
        (100.343, d13, None),
        (17.833, 4.44, 1.62041),
        (211.808, 1.38, None),  # 15
        (-21.719, 7.59, 1.84665),
        (16.579, 0.54, None),
        (44.034, 2.68, 1.71299),
        (-21.104, 0.2, None),
        (15.992, 2.64, 1.755),  # 20
        (-1211.31, d21, None),
        (INF, 5.0, 1.5168),
        (INF, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6320701B1/embodiment-3")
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
print(json.dumps(out))
