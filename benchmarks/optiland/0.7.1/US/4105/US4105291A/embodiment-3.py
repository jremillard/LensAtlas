"""Zoom lens, 13 elements, 8.51186 to 24.22375 mm, f/1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.43  # no value depends on it

POSITIONS = {  # d5, d10, d12, d24
    1: (1.235, 17.567, 12.7, 7.91021),
    2: (11.504, 11.485, 8.513, 7.907649),
    3: (17.608, 1.194, 12.7, 7.902436),
}


def rows(d5, d10, d12, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (122.615, 1.5, 1.7552),  # 1
        (41.239, 8.09, 1.5891),
        (-105.227, 0.15, None),
        (31.72, 4.9, 1.5891),
        (103.332, d5, None),  # 5
        (-1685.956, 0.9, 1.5891),
        (14.518, 3.69, None),
        (-27.172, 0.9, 1.5891),
        (17.613, 2.64, 1.8051),
        (65.988, d10, None),  # 10
        (32.001, 2.68, 1.5891),
        (-163.107, d12, None),
        (INF, 3.5, None),
        (29.092, 2.21, 1.7725),
        (1637.39, 0.1, None),  # 15
        (24.093, 2.4, 1.7725),
        (-128.013, 0.83, None),
        (-19.883, 5.02, 1.8051),
        (13.981, 5.03, None),
        (51.316, 4.4, 1.7725),  # 20
        (-15.99, 0.06, None),
        (14.198, 4.79, 1.7725),
        (-27.792, 0.6, 1.8051),
        (51.29, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US4105291A/embodiment-3")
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
