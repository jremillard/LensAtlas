"""Zoom lens for a compact camera, 10 elements, 38.7923 to 110.516 mm, f/3.7 to 8.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d7, d10, d13, d19
    1: (2.6847, 5.9634, 1.2558, 14.0707, 9.4356),
    2: (15.2484, 1.507, 5.7123, 1.507, 52.51),
}


def rows(d3, d7, d10, d13, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (61.001, 3.893, 1.5186),  # 1
        (-37.921, 1.507, 1.86074),
        (-66.6463, d3, None),
        (-23.2066, 1.256, 1.77279),
        (32.9037, 0.879, None),  # 5
        (25.9209, 1.884, 1.86074),
        (175.3307, d7, None),
        (INF, 1.884, None),
        (60.9239, 1.758, 1.5186),
        (-39.3372, d10, None),  # 10
        (42.3682, 3.265, 1.5186),
        (-12.5805, 1.507, 1.80518),
        (-24.5112, d13, None),
        (-158.5445, 2.888, 1.80518),
        (-26.567, 1.322, None),  # 15
        (-37.6133, 1.381, 1.84042),
        (-302.2108, 4.078, None),
        (-14.9555, 1.507, 1.77279),
        (-191.2889, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5666229A/embodiment-20")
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
print(json.dumps(out))
