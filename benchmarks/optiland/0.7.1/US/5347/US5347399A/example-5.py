"""Zoom lens, 13 elements, 103 to 290 mm, f/4.6 to 5.8. Optiland 0.7.1.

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

POSITIONS = {  # d5, d10, d20, d22
    1: (3.3, 46.87, 5.0, 41.899287),
    2: (18.53, 25.39, 11.24, 41.908879),
    3: (24.76, 3.29, 27.12, 41.836335),
}


def rows(d5, d10, d20, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (97.272, 8.28, 1.58913),  # 1
        (-250.572, 0.22, None),
        (97.769, 8.86, 1.48749),
        (-170.931, 2.75, 1.80518),
        (426.713, d5, None),  # 5
        (333.338, 7.55, 1.80518),
        (-49.683, 1.65, 1.6968),
        (49.683, 5.11, None),
        (-49.683, 1.65, 1.7725),
        (254.959, d10, None),  # 10
        (74.594, 5.01, 1.62299),
        (-133.319, 0.22, None),
        (44.776, 6.56, 1.48749),
        (-87.296, 1.65, 1.80518),
        (285.895, 51.21, None),  # 15
        (48.179, 3.51, 1.51742),
        (947.658, 2.05, None),
        (-37.981, 1.65, 1.7725),
        (37.981, 5.3, 1.68893),
        (-143.018, d20, None),  # 20
        (55.0, 4.0, 1.51633),
        (64.484, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5347399A/example-5")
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
