"""Zoom lens, 11 elements, 39 to 102 mm, f/4 to 8.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d14, d20
    1: (3.5, 13.149, 8.801984),
    2: (10.902, 5.747, 28.909077),
    3: (14.35, 2.299, 49.089782),
}


def rows(d6, d14, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (-70.0, 1.5, 1.834),  # 1
        (50.898, 0.281, None),
        (44.561, 5.288, 1.58913),
        (-44.561, 0.1, None),
        (29.521, 3.205, 1.58913),  # 5
        (127.709, d6, None),
        (-25.233, 1.2, 1.83481),
        (23.994, 2.988, 1.80518),
        (-77.614, 5.961, None),
        (48.984, 6.246, 1.51633),  # 10
        (-11.922, 1.35, 1.80518),
        (-21.814, 0.1, None),
        (175.896, 2.0, 1.58913),
        (-38.142, d14, None),
        (-119.653, 3.293, 1.80518),  # 15
        (-22.544, 1.392, None),
        (-23.591, 1.3, 1.834),
        (288.718, 3.947, None),
        (-15.154, 1.4, 1.7725),
        (-56.923, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4978204A/example-5")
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
