"""Zoom projection lens, 13 elements, focal length 1 to 1.33, f/1.63 to 2.28. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d11, d13, d15, d22, d26
    1: (1.063, 0.103, 1.241, 0.008, 0.008, 0.001335351),
    2: (0.645, 0.131, 0.753, 0.637, 0.258, 0.001138931),
}


def rows(d6, d11, d13, d15, d22, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (3.117, 0.297, 1.713),  # 1
        (18.423, 0.01, None),
        (2.578, 0.086, 1.6968),
        (1.06, 0.471, None),
        (-3.294, 0.066, 1.834),  # 5
        (2.038, d6, None),
        (9.91, 0.071, 1.84666),
        (1.943, 0.409, 1.834),
        (-3.001, 0.017, None),
        (1.887, 0.225, 1.834),  # 10
        (7.059, d11, None),
        (1.9, 0.063, 1.48749),
        (1.247, d13, None),
        (4.219, 0.144, 1.48749),
        (-2.966, d15, None),  # 15
        (1.975, 0.046, 1.51823),
        (1.074, 0.243, None),
        (-0.804, 0.056, 1.72825),
        (2.31, 0.394, 1.497),
        (-1.147, 0.01, None),  # 20
        (6.411, 0.363, 1.62041),
        (-1.713, d22, None),
        (3.322, 0.258, 1.713),
        (-6.523, 0.513, None),
        (INF, 1.321, 1.51633),  # 25
        (INF, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7558002B2/example-4")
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
