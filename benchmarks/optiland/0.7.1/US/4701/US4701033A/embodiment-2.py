"""Zoom lens, 9 elements, 39 to 62 mm, f/3.6 to 4.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d7, d15, d17
    1: (2.5, 6.737, 16.607, 6.382585),
    2: (8.34, 4.744, 10.899, 14.084104),
    3: (15.113, 3.0, 6.144, 20.582935),
}


def rows(d4, d7, d15, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (25.381, 1.5, 1.84666),  # 1
        (18.744, 1.2, None),
        (19.027, 7.5, 1.6968),
        (52.853, d4, None),
        (-48.477, 1.3, 1.7725),  # 5
        (23.059, 2.0, 1.75),
        (67.373, d7, None),
        (36.842, 1.916, 1.7725),
        (-58.631, 0.5, None),
        (18.67, 2.1, 1.713),  # 10
        (128.442, 0.5, None),
        (-51.64, 1.788, 1.80518),
        (20.053, 2.156, None),
        (131.077, 3.115, 1.67339),
        (-24.762, d15, None),  # 15
        (-23.062, 2.5, 1.7725),
        (-97.507, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4701033A/embodiment-2")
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
