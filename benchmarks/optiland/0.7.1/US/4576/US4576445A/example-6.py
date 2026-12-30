"""Zoom lens, 18 elements, 28.8 to 131 mm, f/4.14 to 4.65. Optiland 0.7.1.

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

POSITIONS = {  # d5, d12, d15, d30
    1: (0.252, 15.067, 14.827, 40.283),
    2: (13.588, 7.04, 9.518, 53.62),
    3: (24.79, 3.808, 1.547, 64.822),
}


def rows(d5, d12, d15, d30):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (124.332, 1.1, 1.86074),  # 1
        (56.3, 9.6, 1.56384),
        (-390.0, 0.2, None),
        (40.0, 5.5, 1.6968),
        (141.068, d5, None),  # 5
        (120.614, 0.8, 1.87739),
        (17.104, 4.6, None),
        (178.353, 4.2, 1.7847),
        (-26.914, 0.8, 1.78797),
        (35.068, 0.0, None),  # 10
        (26.268, 1.6, 1.80518),
        (50.543, d12, None),
        (-19.847, 1.0, 1.6516),
        (32.684, 3.55, 1.79631),
        (-52.564, d15, None),  # 15
        (94.773, 3.8, 1.56883),
        (-59.165, 0.2, None),
        (74.562, 6.9, 1.58913),
        (-27.112, 1.0, 1.79504),
        (-80.007, 0.2, None),  # 20
        (31.154, 5.45, 1.4645),
        (-227.133, 6.95, None),
        (-150.792, 3.8, 1.7495),
        (-61.292, 2.6, 1.90265),
        (31.901, 2.55, None),  # 25
        (243.71, 2.6, 1.6223),
        (-44.527, 0.2, None),
        (44.26, 7.15, 1.51118),
        (-22.137, 0.95, 1.78797),
        (-130.769, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US4576445A/example-6")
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
out["f_g2"] = focal_length(build(table[5:12]))
out["f_g3"] = focal_length(build(table[12:15]))
out["f_g4"] = focal_length(build(table[15:30]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
