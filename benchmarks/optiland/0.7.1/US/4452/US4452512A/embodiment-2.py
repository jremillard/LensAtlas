"""Zoom lens, 7 elements, 36 to 68.5 mm. Optiland 0.7.1.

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

POSITIONS = {  # d6, d14
    1: (36.36, 42.26519),
    2: (0.809, 63.01316),
}


def rows(d6, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (41.6846, 2.1, 1.63854),  # 1
        (22.5467, 8.424, None),
        (-428.99, 2.0, 1.63854),
        (49.2969, 4.039, None),
        (35.6905, 4.3, 1.72151),  # 5
        (75.984, d6, None),
        (36.7093, 3.858, 1.6516),
        (-142.8056, 0.374, None),
        (23.8535, 3.431, 1.6516),
        (74.4075, 3.666, None),  # 10
        (-158.9446, 6.245, 1.80518),
        (19.0457, 4.813, None),
        (79.6154, 4.503, 1.63636),
        (-41.3063, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US4452512A/embodiment-2")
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
out["f_g1"] = focal_length(build(table[0:6]))
out["f_g2"] = focal_length(build(table[6:14]))
out["f_g3"] = focal_length(build(table[6:8]))
out["f_g4"] = focal_length(build(table[8:10]))
out["f_g5"] = focal_length(build(table[12:14]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
