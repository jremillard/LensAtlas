"""Zoom lens, 13 elements, 36 to 97 mm, f/3.2 to 4.1. Optiland 0.7.1.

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

POSITIONS = {  # d5, d11, d24
    1: (2.84, 24.1, 53.44),
    2: (16.85, 10.09, 66.25),
    3: (23.04, 3.9, 72.51),
}


def rows(d5, d11, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (82.985, 2.0, 1.80518),  # 1
        (44.35, 10.91, 1.6968),
        (-1099.062, 0.22, None),
        (74.549, 3.35, 1.6968),
        (139.314, d5, None),  # 5
        (144.04, 1.45, 1.83481),
        (26.694, 4.8, None),
        (-48.775, 1.39, 1.6968),
        (20.637, 1.99, None),
        (25.473, 3.0, 1.80518),  # 10
        (153.914, d11, None),
        (-72.765, 2.21, 1.51454),
        (-45.529, 0.28, None),
        (162.963, 2.42, 1.60342),
        (-76.128, 0.1, None),  # 15
        (23.129, 3.58, 1.8061),
        (241.235, 1.41, None),
        (-92.314, 2.0, 1.80518),
        (33.456, 5.23, None),
        (166.725, 1.2, 1.8061),  # 20
        (20.127, 5.57, 1.51633),
        (-27.874, 0.27, None),
        (-76.278, 2.35, 1.64),
        (-51.349, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US4348082A/example-2")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
out["f_g1"] = focal_length(build(table[0:5]))
out["f_g2"] = focal_length(build(table[5:11]))
out["f_g3"] = focal_length(build(table[11:24]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
