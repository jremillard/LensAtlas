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
    1: (0.562, 0.29, 0.245, 0.335),
    2: (0.484, 0.248, 0.394, 0.307),
    3: (0.424, 0.21, 0.53, 0.268),
}


def rows(d4, d8, d12, d14):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (1.63, 0.05, 1.51633),  # 1
        (0.772, 0.282, None),
        (-35.369, 0.05, 1.62041),
        (1.447, d4, None),
        (2.85, 0.218, 1.713),  # 5
        (-2.3, 0.008, None),
        (1.437, 0.148, 1.80518),
        (3.913, d8, None),
        (-11.753, 0.038, 1.84666),
        (1.808, 0.003, None),  # 10
        (1.96, 0.151, 1.51633),
        (-1.493, d12, None),
        (1.548, 0.038, 1.67003),
        (0.852, d14, None),
        (-0.518, 0.042, 1.7552),  # 15
        (3.996, 0.324, 1.51633),
        (-0.741, 0.008, None),
        (686.762, 0.268, 1.713),
        (-1.29, 0.008, None),
        (2.461, 0.222, 1.8061),  # 20
        (-7.87, 0.42, None),
        (INF, 1.145, 1.51633),
        (INF, 0.0161131, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6542311B2/embodiment-4")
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
