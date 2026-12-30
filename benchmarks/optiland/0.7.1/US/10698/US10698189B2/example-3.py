"""Zoom lens, 11 elements, 71.4 to 294 mm, f/4.71 to 6.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d12, d20
    1: (3.117, 28.867, 8.442, 38.51299),
    2: (26.926, 23.778, 10.483, 38.71764),
    3: (51.633, 2.0, 14.781, 64.516894),
}


def rows(d5, d10, d12, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (79.181, 5.916, 1.5168),  # 1
        (-865.935, 0.515, None),
        (123.87, 1.5, 1.62004),
        (37.628, 8.227, 1.5168),
        (402.325, d5, None),  # 5
        (-104.719, 1.0, 1.6968),
        (19.124, 4.14, 1.80518),
        (65.634, 2.236, None),
        (-50.951, 1.0, 1.8061),
        (160.536, d10, None),  # 10
        (102.843, 3.727, 1.5168),
        (-48.859, d12, None),
        (38.795, 5.043, 1.48749),
        (-39.042, 1.0, 1.80518),
        (-165.709, 1.62, None),  # 15
        (INF, 46.334, None),
        (103.4, 3.4, 1.6727),
        (-36.557, 1.727, None),
        (-27.83, 1.0, 1.7725),
        (154.941, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10698189B2/example-3")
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
