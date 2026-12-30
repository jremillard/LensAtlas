"""Zoom lens, 14 elements, 1 to 5.952 mm, f/1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d12, d29
    1: (0.129, 4.122, 0.426, 0.090927),
    2: (2.808, 1.054, 0.815, 0.090936),
    3: (3.952, 0.355, 0.37, 0.089546),
}


def rows(d5, d10, d12, d29):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (12.398, 0.32, 1.80518),  # 1
        (5.779, 1.21, 1.51633),
        (-20.034, 0.02, None),
        (5.485, 0.74, 1.60311),
        (34.404, d5, None),  # 5
        (25.396, 0.15, 1.7725),
        (2.226, 0.53, None),
        (-2.763, 0.13, 1.6968),
        (2.763, 0.39, 1.84666),
        (-51.376, d10, None),  # 10
        (-3.216, 0.13, 1.6968),
        (-26.708, d12, None),
        (INF, 0.16, None),
        (10.937, 0.61, 1.6968),
        (-3.502, 0.13, None),  # 15
        (3.624, 0.49, 1.6968),
        (-76.793, 0.31, None),
        (-3.317, 0.15, 1.80518),
        (-15.134, 0.02, None),
        (1.96, 0.61, 1.6968),  # 20
        (6.157, 0.41, None),
        (4.039, 0.15, 1.80518),
        (1.357, 0.42, None),
        (4.135, 0.43, 1.60311),
        (-4.67, 0.02, None),  # 25
        (2.195, 0.37, 1.6968),
        (7.16, 0.86, None),
        (INF, 0.73, 1.51633),
        (INF, d29, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4525036A/example-9")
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
