"""Zoom lens, 13 elements, 8.71863 to 24.81217 mm, f/0.979. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.44  # no value depends on it

POSITIONS = {  # d5, d10, d12, d24
    1: (1.296, 14.343, 9.9, 7.949547),
    2: (9.511, 9.478, 6.55, 7.949693),
    3: (14.394, 1.245, 9.9, 7.951997),
}


def rows(d5, d10, d12, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (112.031, 2.0, 1.8051),  # 1
        (37.259, 7.52, 1.5891),
        (-76.41, 0.12, None),
        (25.085, 4.51, 1.6229),
        (67.908, d5, None),  # 5
        (-953.365, 0.9, 1.5891),
        (11.473, 3.2, None),
        (-19.418, 0.72, 1.5891),
        (14.172, 2.69, 1.8051),
        (72.777, d10, None),  # 10
        (27.542, 2.68, 1.5891),
        (-107.516, d12, None),
        (INF, 2.5, None),
        (33.893, 2.24, 1.7725),
        (-8678.084, 0.1, None),  # 15
        (21.228, 2.65, 1.7725),
        (-317.316, 1.13, None),
        (-17.769, 5.03, 1.8051),
        (17.058, 3.86, None),
        (84.743, 5.22, 1.7725),  # 20
        (-15.369, 0.07, None),
        (14.317, 4.68, 1.7725),
        (-21.145, 0.6, 1.8051),
        (67.665, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US4105291A/embodiment-1")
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
out["f_a"] = focal_length(build(table[0:5]))
out["f_b"] = focal_length(build(table[5:10]))
out["f_c"] = focal_length(build(table[10:12]))
out["f_d"] = focal_length(build(table[13:24]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
