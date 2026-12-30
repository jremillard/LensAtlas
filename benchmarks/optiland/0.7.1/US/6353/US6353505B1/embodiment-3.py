"""Zoom lens, 13 elements, 29.28 to 101.33 mm, f/3.9 to 5.8. Optiland 0.7.1.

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

POSITIONS = {  # d5, d13, d20, d26
    1: (1.76, 9.15, 5.33, 38.512331),
    2: (14.58, 5.47, 4.18, 47.948913),
    3: (26.46, 1.0, 3.4, 64.978781),
}


def rows(d5, d13, d20, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (164.238, 1.8, 1.84666),  # 1
        (62.621, 7.39, 1.60311),
        (-412.086, 0.1, None),
        (41.619, 5.69, 1.6968),
        (114.183, d5, None),  # 5
        (68.168, 1.5, 1.804),
        (11.191, 4.52, None),
        (-37.416, 1.3, 1.804),
        (54.554, 0.1, None),
        (21.587, 3.05, 1.84666),  # 10
        (-61.158, 0.41, None),
        (-35.634, 1.3, 1.7725),
        (72.639, d13, None),
        (INF, 1.0, None),
        (17.263, 3.54, 1.58913),  # 15
        (-83.741, 0.1, None),
        (20.846, 2.35, 1.58913),
        (58.039, 1.85, None),
        (-18.361, 1.5, 1.84666),
        (-68.675, d20, None),  # 20
        (-111.478, 3.03, 1.51742),
        (-14.686, 0.1, None),
        (39.309, 3.01, 1.51742),
        (-37.768, 2.06, None),
        (-12.065, 1.6, 1.834),  # 25
        (-30.273, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6353505B1/embodiment-3")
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
