"""Projection zoom lens, 13 elements, 1 to 1.2043 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d12, d15, d26
    1: (0.259, 0.514, 0.049, 0.1878427),
    2: (0.197, 0.402, 0.223, 0.187929),
    3: (0.148, 0.287, 0.386, 0.1881268),
}


def rows(d6, d12, d15, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (2.587, 0.204, 1.8061),  # 1
        (-38.599, 0.007, None),
        (1.907, 0.082, 1.62041),
        (0.669, 0.291, None),
        (-1.676, 0.075, 1.497),  # 5
        (0.997, d6, None),
        (1.242, 0.187, 1.74077),
        (-2.62, 0.072, None),
        (-0.955, 0.052, 1.84666),
        (-2.456, 0.006, None),  # 10
        (-4.424, 0.127, 1.7432),
        (-1.11, d12, None),
        (1.997, 0.228, 1.713),
        (-0.812, 0.052, 1.64769),
        (13.325, d15, None),  # 15
        (4.201, 0.067, 1.84666),
        (1.109, 0.223, None),
        (-0.49, 0.086, 1.84666),
        (-0.598, 0.006, None),
        (18.073, 0.41, 1.62041),  # 20
        (-0.657, 0.063, 1.84666),
        (-1.208, 0.006, None),
        (3.033, 0.233, 1.84666),
        (-3.13, 0.299, None),
        (INF, 1.15, 1.51633),  # 25
        (INF, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US6204976B1/embodiment-2")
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["f_group_1"] = focal_length(build(table[0:6]))
out["f_group_2"] = focal_length(build(table[6:12]))
out["f_group_3"] = focal_length(build(table[12:15]))
out["f_group_4"] = focal_length(build(table[15:26]))
print(json.dumps(out))
