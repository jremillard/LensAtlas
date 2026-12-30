"""Camera lens, 7 elements, 100 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (30.995, 4.07, 1.834),  # 1
    (42.282, 0.16, None),
    (29.914, 4.85, 1.7859),
    (41.449, 0.54, None),
    (53.065, 1.62, 1.80518),  # 5
    (22.314, 3.31, None),
    (54.181, 4.46, 1.72342),
    (115.551, 11.48, None),
    (-52.783, 3.47, 1.834),
    (-36.938, 1.6, None),  # 10
    (-24.232, 1.7, 1.64769),
    (-453.111, 0.0, None),
    (-453.111, 6.99, 1.7859),
    (-32.88, 74.086337, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5548447A/table-i")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
