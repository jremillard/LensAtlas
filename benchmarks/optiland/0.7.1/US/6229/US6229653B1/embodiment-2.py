"""Telescope with zoom eyepiece, 8 to 20 times. Optiland 0.7.1.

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

POSITIONS = {  # d7, d10, d13, d15
    1: (10.39, 11.13, 0.4, 19.88),
    2: (6.259, 24.933, 5.236, 5.373),
    3: (5.03, 35.742, 0.4, 0.628),
}


def rows(d7, d10, d13, d15):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (59.2, 4.8, 1.51633),  # 1
        (-43.195, 1.8, 1.62004),
        (-158.49, 34.256, None),
        (INF, 34.0, 1.56883),
        (INF, 2.0, None),  # 5
        (INF, 33.0, 1.56883),
        (INF, d7, None),
        (-11.336, 2.8, 1.84666),
        (-7.6, 1.3, 1.51633),
        (17.179, d10, None),  # 10
        (65.0, 1.6, 1.84666),
        (15.563, 11.33, 1.60311),
        (-19.431, d13, None),
        (31.99, 4.2, 1.6968),
        (-104.8, d15, None),  # 15
        (17.416, 2.5, 1.51633),
        (27.773, 14.2, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US6229653B1/embodiment-2")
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
out["f_objective"] = focal_length(build(table[0:3]))
out["f_eyepiece_1"] = focal_length(build(table[7:17]))
table = rows(*POSITIONS[2])
out["f_eyepiece_2"] = focal_length(build(table[7:17]))
table = rows(*POSITIONS[3])
out["f_eyepiece_3"] = focal_length(build(table[7:17]))
print(json.dumps(out))
