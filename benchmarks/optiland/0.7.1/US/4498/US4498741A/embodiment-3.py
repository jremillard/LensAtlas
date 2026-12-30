"""Zoom lens, 18 elements, 35.81 to 103.041 mm, f/3.5 to 4.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d12, d17, d22, d30
    1: (2.0, 26.0, 3.248, 6.882, 54.913),
    2: (15.0, 13.0, 5.068, 3.921, 64.203),
    3: (25.0, 3.0, 7.831, 1.0, 74.204),
}


def rows(d5, d12, d17, d22, d30):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (180.043, 2.0, 1.80518),  # 1
        (69.055, 6.8, 1.62299),
        (-256.509, 0.2, None),
        (58.556, 5.3, 1.62299),
        (132.053, d5, None),  # 5
        (-3676.132, 1.2, 1.713),
        (21.792, 6.55, None),
        (-71.439, 2.8, 1.80518),
        (-39.242, 1.2, 1.7725),
        (108.38, 0.2, None),  # 10
        (42.41, 3.0, 1.80518),
        (99.233, d12, None),
        (77.51, 3.8, 1.62299),
        (-32.744, 1.0, 1.80518),
        (-51.775, 0.2, None),  # 15
        (30.599, 3.5, 1.62299),
        (299.075, d17, None),
        (240.352, 3.0, 1.71736),
        (-30.606, 1.2, 1.713),
        (66.053, 1.8, None),  # 20
        (-33.222, 1.0, 1.713),
        (123.353, d22, None),
        (-77.126, 5.5, 1.713),
        (-16.55, 1.0, 1.80518),
        (-27.355, 0.2, None),  # 25
        (-225.578, 1.0, 1.8061),
        (23.987, 7.5, 1.62299),
        (-54.984, 0.2, None),
        (51.229, 5.0, 1.62299),
        (130.32, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US4498741A/embodiment-3")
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
out["fg1"] = focal_length(build(table[0:5]))
out["fg2"] = focal_length(build(table[5:12]))
out["fg3"] = focal_length(build(table[12:17]))
out["fg4"] = focal_length(build(table[17:22]))
out["fg5"] = focal_length(build(table[22:30]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
