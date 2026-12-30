"""Zoom lens, 14 elements, 0.27 to 2.78 mm, f/1.8 to 2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 18
EPD = 0.014  # no value depends on it

POSITIONS = {  # d7, d12, d14, d26
    1: (0.031, 1.402, 0.122, 0.5728116),
    2: (0.994, 0.258, 0.303, 0.5733466),
    3: (1.373, 0.155, 0.028, 0.5741964),
}


def rows(d7, d12, d14, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (123.127, 0.11, 1.805),  # 1
        (2.801, 0.43, 1.62),
        (-5.218, 0.0, None),
        (2.308, 0.17, 1.622),
        (4.175, 0.0, None),  # 5
        (1.643, 0.24, 1.643),
        (3.972, d7, None),
        (4.332, 0.04, 1.691),
        (0.473, 0.23, None),
        (-1.128, 0.04, 1.62),  # 10
        (0.626, 0.15, 1.805),
        (3.189, d12, None),
        (-0.99, 0.04, 1.788),
        (-3.946, d14, None),
        (0.982, 0.1, 1.682),  # 15
        (-3.593, 0.04, None),
        (INF, 0.22, 1.517),
        (INF, 0.17, None),
        (1.885, 0.09, 1.744),
        (-2.897, 0.02, None),  # 20
        (0.653, 0.11, 1.744),
        (INF, 0.03, None),
        (-0.869, 0.31, 1.847),
        (0.506, 0.05, None),
        (1.404, 0.21, 1.735),  # 25
        (-0.533, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4087160A/table-b")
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
