"""Zoom lens, 12 elements, 103 to 290 mm, f/4.6 to 5.7. Optiland 0.7.1.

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

POSITIONS = {  # d5, d10, d20
    1: (3.0, 44.28, 48.85301),
    2: (18.65, 23.75, 53.746298),
    3: (24.68, 2.97, 68.493658),
}


def rows(d5, d10, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (88.8, 7.65, 1.51633),  # 1
        (-206.849, 0.2, None),
        (96.9, 7.4, 1.48749),
        (-148.0, 2.5, 1.80518),
        (872.5, d5, None),  # 5
        (624.975, 5.25, 1.80518),
        (-42.418, 1.5, 1.6968),
        (55.71, 4.46, None),
        (-49.497, 1.5, 1.7725),
        (186.723, d10, None),  # 10
        (61.254, 5.0, 1.60311),
        (-120.0, 0.2, None),
        (41.721, 6.3, 1.48749),
        (-73.562, 1.5, 1.80518),
        (257.881, 45.96, None),  # 15
        (46.58, 2.9, 1.53172),
        (340.8, 1.99, None),
        (-31.819, 1.5, 1.8061),
        (31.819, 5.0, 1.76182),
        (-118.5, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5347399A/example-1")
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
