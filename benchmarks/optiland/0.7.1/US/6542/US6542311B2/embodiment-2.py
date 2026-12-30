"""Zoom projection lens, 1.15 times. Optiland 0.7.1.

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

POSITIONS = {  # d4, d8, d12, d14
    1: (0.257, 0.285, 0.206, 0.312),
    2: (0.198, 0.247, 0.335, 0.28),
    3: (0.151, 0.215, 0.457, 0.235),
}


def rows(d4, d8, d12, d14):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (1.452, 0.046, 1.65844),  # 1
        (0.654, 0.253, None),
        (-1.656, 0.046, 1.51633),
        (4.095, d4, None),
        (6.635, 0.142, 1.7725),  # 5
        (-2.169, 0.008, None),
        (1.208, 0.166, 1.8061),
        (-152.27, d8, None),
        (-7.254, 0.035, 1.80518),
        (1.919, 0.003, None),  # 10
        (2.118, 0.134, 1.62041),
        (-1.508, d12, None),
        (1.493, 0.035, 1.48749),
        (0.776, d14, None),
        (-0.475, 0.038, 1.80518),  # 15
        (2.972, 0.281, 1.58913),
        (-0.72, 0.008, None),
        (-21.862, 0.194, 1.83481),
        (-1.405, 0.008, None),
        (2.424, 0.198, 1.834),  # 20
        (-4.617, 0.2, None),
        (INF, 1.009, 1.51633),
        (INF, 0.0450981, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6542311B2/embodiment-2")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
