"""Copier lens, 8 elements, 99.989 mm, f/4.5. Optiland 0.7.1.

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
DISTANCE = 184.129  # of the object

ROWS = [  # radius, thickness, index
    (31.831, 6.973, 1.7433),  # 1
    (-164.168, 0.047, None),
    (-158.572, 4.571, 1.6134),
    (20.024, 1.236, None),
    (23.571, 1.399, 1.51009),  # 5
    (17.825, 2.915, 1.497),
    (41.459, 0.979, None),
    (INF, 0.979, None),
    (-41.459, 2.915, 1.497),
    (-17.825, 1.399, 1.51009),  # 10
    (-23.571, 1.236, None),
    (-20.024, 4.571, 1.6134),
    (158.572, 0.047, None),
    (164.168, 6.973, 1.7433),
    (-31.831, 184.129, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4836664A/example-3")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["m"] = magnification(lens)
print(json.dumps(out))
