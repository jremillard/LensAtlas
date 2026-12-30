"""Zoom lens, 12 elements, 1 to 4.753 mm, f/1.8 to 2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d13, d24
    1: (0.125, 1.489, 0.55, 1.623958),
    2: (1.081, 1.051, 0.033, 1.623392),
    3: (1.519, 0.096, 0.55, 1.622176),
}


def rows(d5, d10, d13, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (6.471, 0.15, 1.80518),  # 1
        (2.689, 0.593, 1.58913),
        (-8.183, 0.011, None),
        (2.098, 0.36, 1.58913),
        (7.249, d5, None),  # 5
        (25.887, 0.068, 1.697),
        (0.863, 0.216, None),
        (-1.191, 0.068, 1.6935),
        (1.012, 0.3, 1.80518),
        (-13.014, d10, None),  # 10
        (2.949, 0.39, 1.62374),
        (-1.374, 0.068, 1.80518),
        (-3.288, d13, None),
        (INF, 0.563, 1.51633),
        (INF, 0.187, None),  # 15
        (INF, 0.21, None),
        (4.211, 0.203, 1.72342),
        (-3.553, 0.061, None),
        (-1.671, 0.103, 1.80518),
        (-2.615, 0.85, None),  # 20
        (4.574, 0.103, 1.84666),
        (1.19, 0.123, None),
        (1.526, 0.357, 1.7725),
        (-2.272, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4506970A/example-1")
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
print(json.dumps(out))
