"""Zoom lens, 18 elements, 28.921 to 98.003 mm, f/3.5 to 4.3. Optiland 0.7.1.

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
    1: (2.0, 28.0, 1.949, 10.585, 51.559),
    2: (14.5, 15.5, 4.474, 6.647, 58.904),
    3: (27.0, 3.0, 10.974, 1.0, 71.489),
}


def rows(d5, d12, d17, d22, d30):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (132.24, 2.0, 1.80518),  # 1
        (65.018, 7.5, 1.62299),
        (-3290.247, 0.2, None),
        (66.017, 4.5, 1.62299),
        (211.638, d5, None),  # 5
        (192.963, 1.2, 1.7725),
        (21.617, 6.55, None),
        (-79.329, 2.8, 1.80518),
        (-42.005, 1.2, 1.7725),
        (85.784, 0.2, None),  # 10
        (40.526, 3.0, 1.80518),
        (81.73, d12, None),
        (79.457, 3.8, 1.62299),
        (-35.855, 1.0, 1.80518),
        (-55.276, 0.2, None),  # 15
        (30.264, 3.5, 1.62299),
        (121.126, d17, None),
        (108.173, 3.0, 1.71736),
        (-28.723, 1.2, 1.713),
        (61.234, 1.5, None),  # 20
        (-33.16, 1.0, 1.713),
        (131.613, d22, None),
        (-74.484, 5.5, 1.713),
        (-15.476, 1.0, 1.80518),
        (-27.695, 0.2, None),  # 25
        (-268.309, 1.0, 1.8061),
        (27.689, 7.5, 1.62299),
        (-50.264, 0.2, None),
        (46.461, 5.0, 1.62299),
        (117.881, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US4498741A/embodiment-2")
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
