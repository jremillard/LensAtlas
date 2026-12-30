"""Zoom lens, 6 elements, 10 to 15.37 mm, f/3.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.5  # no value depends on it

POSITIONS = {  # d7, d9, d13, d22
    1: (0.605, 0.55, 1.836, 2.08409),
    2: (0.467, 1.314, 1.209, 2.08405),
    3: (0.605, 1.946, 0.44, 2.08214),
}


def rows(d7, d9, d13, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (INF, 0.1649, None),  # 1
        (INF, 0.5498, 1.51633),
        (INF, 1.9241, None),
        (INF, 0.5498, 1.51633),
        (INF, 1.7592, None),  # 5
        (INF, 4.9478, 1.79952),
        (INF, d7, None),
        (4.9648, 1.6877, 1.51633),
        (13.928, d9, None),
        (INF, 4.1012, 1.54869),  # 10
        (INF, 0.6597, None),
        (-4.7383, 0.4398, 1.883),
        (9.337, d13, None),
        (INF, 1.7097, 1.72916),
        (-10.2677, 0.11, None),  # 15
        (20.7735, 1.3744, 1.72916),
        (-12.0027, 0.11, None),
        (6.5805, 1.6218, 1.72916),
        (-71.5316, 0.5333, 1.84666),
        (12.2617, 1.028, None),  # 20
        (INF, 5.7724, 1.54869),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4874232A/embodiment-2")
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
