"""Zoom lens, 7 elements, 16.79 to 27 mm, f/3.6 to 4.6. Optiland 0.7.1.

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

POSITIONS = {  # d6, d15
    1: (13.91, 41.253846),
    2: (7.7, 46.002666),
    3: (1.31, 53.838842),
}


def rows(d6, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (119.209, 1.5, 1.7725),  # 1
        (13.836, 8.59, None),
        (-118.743, 1.5, 1.804),
        (24.504, 0.1, None),
        (20.267, 12.19, 1.7552),  # 5
        (-297.354, d6, None),
        (INF, 1.2, None),
        (20.942, 3.16, 1.6968),
        (-35.434, 0.91, None),
        (-16.512, 4.86, 1.834),  # 10
        (-24.991, 0.41, None),
        (106.058, 1.5, 1.80518),
        (20.581, 1.26, None),
        (67.502, 3.5, 1.60311),
        (-22.784, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5724193A/table-3")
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
