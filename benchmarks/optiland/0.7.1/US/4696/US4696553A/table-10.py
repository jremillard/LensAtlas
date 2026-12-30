"""Zoom lens, 13 elements, 1 to 5.4 mm, f/1.4 to 2. Optiland 0.7.1.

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

POSITIONS = {  # d5, d10, d15, d16, d23
    1: (0.03, 2.27, 0.09, 0.04, 1.029497),
    2: (1.12, 1.18, 1.18, 0.24, 0.8249233),
    3: (2.21, 0.09, 1.74, 0.09, 1.491533),
}


def rows(d5, d10, d15, d16, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (17.539, 0.2, 1.80518),  # 1
        (6.542, 0.75, 1.51633),
        (-7.155, 0.01, None),
        (4.207, 0.55, 1.51633),
        (16.468, d5, None),  # 5
        (3.194, 0.1, 1.7725),
        (1.244, 0.46, None),
        (-1.244, 0.1, 1.7725),
        (2.212, 0.32, 1.84666),
        (-4.498, d10, None),  # 10
        (9.376, 0.27, 1.7725),
        (-4.661, 0.01, None),
        (2.879, 0.55, 1.7725),
        (-1.635, 0.09, 1.84666),
        (-24.739, d15, None),  # 15
        (INF, d16, None),
        (2.143, 0.27, 1.51633),
        (-4.722, 0.09, 1.7495),
        (3.35, 0.51, None),
        (0.948, 0.09, 1.80518),  # 20
        (0.823, 0.18, None),
        (2.369, 0.36, 1.64769),
        (-8.949, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4696553A/table-10")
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
