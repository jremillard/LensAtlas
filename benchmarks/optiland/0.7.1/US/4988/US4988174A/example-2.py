"""Zoom lens, 14 elements, 1 to 7.6 mm, f/1.2 to 1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d12, d29
    1: (0.16, 3.25, 0.37, 0.351703),
    2: (2.1, 0.78, 0.9, 0.349089),
    3: (3.21, 0.45, 0.12, 0.350576),
}


def rows(d5, d10, d12, d29):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (14.1, 0.21, 1.80518),  # 1
        (4.869, 0.79, 1.60311),
        (-11.992, 0.02, None),
        (3.964, 0.45, 1.6968),
        (10.483, d5, None),  # 5
        (20.812, 0.11, 1.7725),
        (1.637, 0.44, None),
        (-2.01, 0.1, 1.6968),
        (2.01, 0.29, 1.84666),
        (-61.022, d10, None),  # 10
        (-3.437, 0.12, 1.6968),
        (-30.932, d12, None),
        (14.757, 0.51, 1.60311),
        (-2.751, 0.11, None),
        (INF, 0.22, None),  # 15
        (3.166, 0.57, 1.63854),
        (-6.885, 0.19, None),
        (-2.896, 0.15, 1.80518),
        (22.174, 0.02, None),
        (2.304, 0.58, 1.65844),  # 20
        (-23.26, 1.13, None),
        (16.451, 0.09, 1.834),
        (1.346, 0.14, None),
        (3.77, 0.29, 1.51633),
        (-3.378, 0.02, None),  # 25
        (1.564, 0.38, 1.62299),
        (34.6, 0.56, None),
        (INF, 0.67, 1.51633),
        (INF, d29, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4988174A/example-2")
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
