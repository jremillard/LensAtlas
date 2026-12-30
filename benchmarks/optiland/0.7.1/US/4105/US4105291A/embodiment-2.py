"""Zoom lens, 13 elements, 8.70759 to 24.81663 mm, f/1.006. Optiland 0.7.1.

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

POSITIONS = {  # d5, d10, d12, d25
    1: (1.791, 15.056, 10.134, 7.881753),
    2: (10.462, 9.92, 6.5, 7.881805),
    3: (15.599, 1.249, 10.134, 7.881929),
}


def rows(d5, d10, d12, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (103.693, 2.0, 1.8051),  # 1
        (36.803, 7.44, 1.5891),
        (-90.863, 0.12, None),
        (27.115, 4.4, 1.5891),
        (96.972, d5, None),  # 5
        (-921.159, 0.9, 1.6229),
        (11.497, 3.38, None),
        (-18.128, 0.9, 1.5163),
        (15.291, 2.63, 1.8051),
        (76.146, d10, None),  # 10
        (34.963, 2.56, 1.5891),
        (-69.154, d12, None),
        (INF, 2.5, None),
        (31.099, 2.27, 1.6935),
        (405.807, 0.1, None),  # 15
        (23.775, 2.73, 1.7725),
        (-90.508, 1.01, None),
        (-18.182, 5.04, 1.8051),
        (16.803, 3.88, None),
        (67.616, 4.89, 1.6935),  # 20
        (-14.905, 0.1, None),
        (13.89, 4.9, 1.7725),
        (-30.63, 0.16, None),
        (-28.867, 0.8, 1.8051),
        (58.855, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US4105291A/embodiment-2")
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
out["f_d"] = focal_length(build(table[13:25]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
