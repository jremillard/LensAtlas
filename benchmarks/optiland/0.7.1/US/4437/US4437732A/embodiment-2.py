"""Zoom lens, 18 elements, 28.888 to 132.276 mm, f/4 to 4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d12, d17, d22, d30
    1: (1.886, 31.642, 1.786, 9.972, 53.405),
    2: (11.0, 21.5, 3.1, 8.0, 60.814),
    3: (23.0, 14.5, 4.8, 6.0, 67.125),
    4: (35.0, 10.0, 6.5, 4.0, 69.814),
    5: (47.124, 5.256, 8.988, 1.589, 68.215),
}


def rows(d5, d12, d17, d22, d30):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (116.691, 2.0, 1.80518),  # 1
        (61.756, 7.6, 1.62299),
        (2363.005, 0.1, None),
        (52.223, 4.5, 1.62299),
        (83.794, d5, None),  # 5
        (88.47, 1.2, 1.7725),
        (19.354, 6.55, None),
        (-94.46, 2.8, 1.80518),
        (-35.285, 1.2, 1.7725),
        (87.81, 0.2, None),  # 10
        (33.119, 2.4, 1.80518),
        (40.708, d12, None),
        (55.135, 4.0, 1.58913),
        (-36.777, 1.0, 1.80518),
        (-45.243, 0.1, None),  # 15
        (25.142, 3.8, 1.51633),
        (756.094, d17, None),
        (458.443, 3.0, 1.71736),
        (-21.726, 1.0, 1.7725),
        (54.509, 1.25, None),  # 20
        (-38.471, 1.0, 1.7725),
        (88.589, d22, None),
        (-81.678, 5.0, 1.713),
        (-16.168, 1.0, 1.80518),
        (-27.256, 0.1, None),  # 25
        (-1253.462, 1.0, 1.8061),
        (24.851, 7.0, 1.58913),
        (-66.642, 0.1, None),
        (41.868, 7.0, 1.51633),
        (213.165, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4437732A/embodiment-2")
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
out["bf_5"] = focus(lens)
out["f_g1"] = None  # this program cannot calculate it
out["f_g2"] = None  # this program cannot calculate it
out["f_g3"] = None  # this program cannot calculate it
out["f_g4"] = None  # this program cannot calculate it
out["f_g5"] = None  # this program cannot calculate it
print(json.dumps(out))
