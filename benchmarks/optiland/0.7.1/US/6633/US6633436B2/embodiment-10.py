"""Zoom projection lens, 12 elements, 33.19 to 43.14 mm, f/1.7 to 2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d12, d15, d17, d22, d26
    1: (13.16, 5.34, 9.13, 8.96, 0.96, 0.984111),
    2: (7.64, 3.36, 11.43, 8.64, 6.48, 0.987301),
    3: (3.48, 0.97, 14.25, 8.22, 10.64, 0.984227),
}


def rows(d8, d12, d15, d17, d22, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (108.157, 5.58, 1.65844),  # 1
        (-358.099, 0.19, None),
        (90.704, 2.2, 1.60311),
        (27.248, 10.73, None),
        (-55.302, 1.7, 1.51633),  # 5
        (79.866, 5.12, None),
        (118.279, 2.33, 1.834),
        (1135.971, d8, None),
        (89.78, 3.9, 1.834),
        (-68.809, 1.18, None),  # 10
        (-39.73, 1.3, 1.69895),
        (-8466.357, d12, None),
        (54.067, 5.15, 1.6968),
        (-67.922, 3.54, None),
        (INF, d15, None),  # 15
        (45.413, 1.1, 1.51633),
        (24.513, d17, None),
        (-17.844, 1.5, 1.76182),
        (169.94, 8.24, 1.51633),
        (-24.607, 0.19, None),  # 20
        (-107.661, 5.47, 1.6968),
        (-34.76, d22, None),
        (57.17, 6.63, 1.7859),
        (-341.017, 15.0, None),
        (INF, 32.0, 1.51633),  # 25
        (INF, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6633436B2/embodiment-10")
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
