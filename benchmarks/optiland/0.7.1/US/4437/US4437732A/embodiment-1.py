"""Zoom lens, 18 elements, 28.969 to 131.863 mm, f/4 to 4.62. Optiland 0.7.1.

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
    1: (1.88, 28.12, 1.124, 8.697, 56.044),
    2: (14.039, 17.691, 3.114, 6.707, 63.499),
    3: (23.297, 12.765, 4.434, 5.387, 68.351),
    4: (32.385, 8.879, 5.644, 4.177, 72.333),
    5: (46.113, 3.87, 7.384, 2.437, 72.799),
}


def rows(d5, d12, d17, d22, d30):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (154.085, 2.0, 1.80518),  # 1
        (71.16, 7.0, 1.62299),
        (-408.75, 0.1, None),
        (50.885, 4.5, 1.62299),
        (82.75, d5, None),  # 5
        (133.87, 1.2, 1.7725),
        (17.125, 6.44, None),
        (-119.741, 2.5, 1.80518),
        (-37.04, 1.0, 1.7725),
        (73.977, 0.1, None),  # 10
        (27.602, 2.2, 1.80518),
        (39.973, d12, None),
        (65.439, 4.75, 1.58913),
        (-20.4, 1.0, 1.80518),
        (-29.765, 0.1, None),  # 15
        (21.416, 3.46, 1.51633),
        (65.918, d17, None),
        (119.573, 3.76, 1.71736),
        (-17.128, 1.0, 1.7725),
        (41.633, 1.49, None),  # 20
        (-34.68, 1.0, 1.7725),
        (140.021, d22, None),
        (-129.801, 4.95, 1.713),
        (-16.485, 1.0, 1.80518),
        (-27.188, 0.3, None),  # 25
        (-97.088, 1.0, 1.8061),
        (24.597, 7.5, 1.58913),
        (-45.921, 0.3, None),
        (42.314, 4.16, 1.51633),
        (312.792, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4437732A/embodiment-1")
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
