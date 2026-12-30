"""Zoom lens, 7 elements, 28.8 to 54.4 mm, f/4.1 to 5.77. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d15
    1: (24.105, 36.039766),
    2: (11.188, 43.427069),
    3: (1.818, 53.553896),
}


def rows(d6, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (41.13, 1.4, 1.67003),  # 1
        (16.413, 6.1, None),
        (-73.898, 1.2, 1.744),
        (85.672, 1.1, None),
        (31.391, 3.2, 1.70055),  # 5
        (222.79, d6, None),
        (INF, 1.0, None),
        (31.254, 2.4, 1.6968),
        (-111.963, 0.15, None),
        (14.627, 3.5, 1.6228),  # 10
        (25.607, 2.3, None),
        (-843.462, 4.0, 1.80518),
        (13.604, 2.0, None),
        (37.222, 2.0, 1.6398),
        (-37.21, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5969881A/embodiment-2")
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
