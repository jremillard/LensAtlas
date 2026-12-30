"""Endoscope objective, 6 elements, 0.97 to 1.01 mm, f/9.55 to 11.72. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7  # not given in the patent
EPD = 0.049  # no value depends on it

POSITIONS = {  # d9, d14
    1: (0.11, -0.01869482),
    2: (0.91, -0.01295125),
}


def rows(d9, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (INF, 0.1534, 1.57135),  # 1
        (0.3578, 0.1678, None),
        (1.8555, 0.4111, 1.80518),
        (INF, 0.0163, None),
        (INF, 0.5018, 1.48749),  # 5
        (-0.5889, 0.1217, None),
        (INF, 0.5332, 1.53996),
        (-0.5918, 0.1775, 1.80518),
        (-1.1384, d9, None),
        (10.0, 0.4558, 1.51633),  # 10
        (INF, 0.0212, None),
        (INF, 0.9357, 1.51633),
        (INF, 1.0322, 1.51633),
        (INF, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6582362B2/embodiment-4")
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
print(json.dumps(out))
