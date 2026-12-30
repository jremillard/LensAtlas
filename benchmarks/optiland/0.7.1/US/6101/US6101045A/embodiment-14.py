"""Zoom lens, 16 elements, 103 to 388 mm, f/4.6. Optiland 0.7.1.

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

POSITIONS = {  # d6, d10, d14, d20, d26
    1: (6.436, 62.503, 9.231, 26.668, 50.026805),
    2: (49.435, 27.184, 44.551, 18.129, 58.572483),
    3: (78.731, 11.93, 59.804, 0.8, 75.911732),
}


def rows(d6, d10, d14, d20, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (166.43, 2.746, 1.80518),  # 1
        (108.177, 0.01, 1.514),
        (108.177, 7.24, 1.48749),
        (-348.883, 0.2, None),
        (111.339, 4.983, 1.48749),  # 5
        (395.382, d6, None),
        (-154.939, 1.423, 1.805),
        (36.001, 2.415, None),
        (39.633, 3.592, 1.78472),
        (215.024, d10, None),  # 10
        (-178.514, 1.593, 1.84666),
        (210.531, 2.574, None),
        (284.527, 5.289, 1.60729),
        (-61.28, d14, None),
        (58.478, 6.45, 1.51728),  # 15
        (-39.975, 0.01, 1.514),
        (-39.975, 1.361, 1.8075),
        (-79.44, 0.2, None),
        (48.492, 2.0, 1.48749),
        (95.172, d20, None),  # 20
        (70.393, 1.169, 1.78831),
        (27.038, 1.262, None),
        (100.16, 1.097, 1.7725),
        (28.182, 0.01, 1.514),
        (28.182, 3.197, 1.7985),  # 25
        (55.917, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6101045A/embodiment-14")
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
