"""Zoom lens, 11 elements, 71.4 to 204.7 mm, f/4. Optiland 0.7.1.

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

POSITIONS = {  # d5, d10, d13, d19
    1: (2.61, 33.03, 16.24, 55.294955),
    2: (43.79, 0.7, 7.6, 54.323829),
}


def rows(d5, d10, d13, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (85.928, 5.87, 1.51633),  # 1
        (3163.754, 0.15, None),
        (74.621, 2.7, 1.80518),
        (46.745, 9.5, 1.51633),
        (270.121, d5, None),  # 5
        (-478.136, 1.2, 1.60311),
        (36.785, 4.76, None),
        (-44.609, 1.5, 1.6968),
        (41.313, 4.5, 1.80518),
        (-751.821, d10, None),  # 10
        (92.526, 6.47, 1.48749),
        (-29.544, 1.7, 1.80518),
        (-48.631, d13, None),
        (31.661, 4.85, 1.48749),
        (90.635, 33.59, None),  # 15
        (76.086, 3.88, 1.5231),
        (-150.885, 3.1, None),
        (-25.971, 1.9, 1.54072),
        (-93.715, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4740063A/example-3")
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
print(json.dumps(out))
