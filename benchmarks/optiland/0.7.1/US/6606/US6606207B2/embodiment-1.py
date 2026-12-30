"""Reproduction lens, 6 elements, 37.87 mm, f/5.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (14.178, 4.19, 1.6968),  # 1
    (20.342, 0.68, None),
    (-32.098, 2.24, 1.76182),
    (151.664, 0.28, None),
    (INF, 1.0, None),  # 5
    (23.004, 6.2, 1.7725),
    (-19.472, 0.52, None),
    (-11.661, 4.13, 1.74077),
    (-13.398, 5.13, None),
    (-11.155, 1.49, 1.62588),  # 10
    (-16.705, 1.29, None),
    (-10.82, 1.79, 1.60342),
    (-19.652, 2.3, None),
    (INF, 0.7, 1.51633),
    (INF, 1.3, None),  # 15
    (INF, 0.7, 1.51633),
    (INF, 18.630265, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6606207B2/embodiment-1")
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
