"""Telephoto lens, 16 elements, 294.28 mm, f/4.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 22
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 0.0, None),  # 1
    (INF, 0.0, None),
    (130.284, 9.05, 1.497),
    (-356.376, 1.0, None),
    (112.132, 7.0, 1.497),  # 5
    (2019.924, 3.12, None),
    (-378.439, 2.5, 1.816),
    (443.781, 3.16, None),
    (84.662, 8.81, 1.497),
    (-2126.642, 2.26, None),  # 10
    (464.562, 2.08, 1.72916),
    (135.009, 17.92, None),
    (INF, 0.0, None),
    (72.538, 2.0, 1.72916),
    (36.937, 7.8, 1.43875),  # 15
    (201.138, 1.44, None),
    (INF, 2.5, None),
    (INF, 16.52, None),
    (669.312, 2.46, 1.84666),
    (-146.217, 1.09, 1.816),  # 20
    (63.67, 26.14, None),
    (INF, 1.26, None),
    (107.461, 1.0, 1.84666),
    (33.036, 3.9, 1.603),
    (-103.883, 6.71, None),  # 25
    (121.257, 4.0, 1.80518),
    (-39.538, 1.0, 1.755),
    (28.312, 4.4, None),
    (-69.204, 1.0, 1.816),
    (84.343, 3.5, None),  # 30
    (81.637, 2.68, 1.62004),
    (-88.059, 1.77, None),
    (57.133, 2.75, 1.54814),
    (-255.125, 47.850414, None),  # 34
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9400371B2/example-4")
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
