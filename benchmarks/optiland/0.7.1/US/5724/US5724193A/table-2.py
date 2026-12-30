"""Zoom lens, 8 elements, 16.78 to 27 mm, f/3.6 to 4.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.84  # no value depends on it

POSITIONS = {  # d6, d17
    1: (17.53, 40.50367),
    2: (10.97, 45.552751),
    3: (4.23, 53.895548),
}


def rows(d6, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (130.067, 1.5, 1.7725),  # 1
        (13.724, 9.16, None),
        (-76.652, 1.5, 1.804),
        (28.591, 0.1, None),
        (22.385, 10.2, 1.71736),  # 5
        (-112.571, d6, None),
        (INF, 1.2, None),
        (87.421, 2.19, 1.64769),
        (-51.177, 0.1, None),
        (18.89, 3.24, 1.48749),  # 10
        (-42.356, 0.55, None),
        (-24.801, 6.75, 1.834),
        (-38.928, 0.2, None),
        (-518.306, 1.5, 1.80518),
        (21.727, 1.42, None),  # 15
        (165.986, 2.77, 1.6516),
        (-24.258, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5724193A/table-2")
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
