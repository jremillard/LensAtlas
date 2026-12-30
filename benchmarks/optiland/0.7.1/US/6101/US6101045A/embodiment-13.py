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
    1: (6.892, 59.925, 5.914, 25.709, 49.81307),
    2: (49.392, 27.488, 38.351, 17.516, 58.006355),
    3: (79.188, 11.93, 53.909, 0.8, 74.725509),
}


def rows(d6, d10, d14, d20, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (167.096, 2.746, 1.80518),  # 1
        (107.646, 0.01, 1.514),
        (107.646, 7.24, 1.48749),
        (-361.42, 0.2, None),
        (112.509, 4.983, 1.48749),  # 5
        (442.521, d6, None),
        (-132.645, 1.423, 1.805),
        (36.331, 2.415, None),
        (40.16, 3.592, 1.78472),
        (281.044, d10, None),  # 10
        (-201.161, 1.593, 1.84666),
        (161.464, 2.574, None),
        (169.703, 5.289, 1.60729),
        (-60.029, d14, None),
        (64.506, 6.45, 1.51728),  # 15
        (-45.291, 0.01, 1.514),
        (-45.291, 1.361, 1.8075),
        (-95.231, 0.2, None),
        (44.562, 1.5, 1.48749),
        (113.719, d20, None),  # 20
        (104.733, 1.169, 1.781),
        (28.042, 1.262, None),
        (109.941, 1.097, 1.7725),
        (28.854, 0.01, 1.514),
        (28.854, 3.197, 1.7985),  # 25
        (62.97, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6101045A/embodiment-13")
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
