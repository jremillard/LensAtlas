"""Zoom lens, 15 elements, 25.7 to 73 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 17  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d16, d21, d26
    1: (31.928, 4.16, 8.635, 41.15717),
    2: (12.154, 10.107, 5.47, 47.52303),
    3: (1.242, 19.043, 1.194, 56.61048),
}


def rows(d9, d16, d21, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (84.928, 1.6, 1.67003),  # 1
        (31.837, 8.1, None),
        (256.904, 4.2, 1.713),
        (-127.262, 0.1, None),
        (113.601, 1.4, 1.62041),  # 5
        (49.737, 4.6, None),
        (-131.053, 1.3, 1.713),
        (22.236, 6.0, 1.80518),
        (63.486, d9, None),
        (96.464, 2.3, 1.713),  # 10
        (-167.838, 0.1, None),
        (63.858, 0.9, 1.84666),
        (20.058, 5.2, 1.755),
        (196.304, 0.1, None),
        (30.338, 3.9, 1.62041),  # 15
        (-274.039, d16, None),
        (-71.458, 2.1, 1.80518),
        (-22.061, 0.9, 1.713),
        (65.142, 2.3, None),
        (-35.803, 0.9, 1.6968),  # 20
        (259.242, d21, None),
        (-294.242, 3.1, 1.6968),
        (-25.251, 0.1, None),
        (165.577, 7.0, 1.58913),
        (-15.718, 1.0, 1.834),  # 25
        (-52.669, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4653873A/embodiment-4")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
