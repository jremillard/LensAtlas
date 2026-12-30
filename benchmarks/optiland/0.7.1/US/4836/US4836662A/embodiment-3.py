"""Zoom lens, 11 elements, 72.45 to 193 mm, f/3.5 to 4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d8, d19
    1: (1.514, 27.451, 48.283973),
    2: (20.771, 14.4, 61.335412),
    3: (37.865, 1.2, 74.53665),
}


def rows(d3, d8, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (79.567, 2.3, 1.80518),  # 1
        (44.857, 10.0, 1.58267),
        (-285.287, d3, None),
        (337.164, 5.01, 1.80518),
        (-36.739, 1.45, 1.66755),  # 5
        (48.075, 5.1, None),
        (-35.811, 1.03, 1.6968),
        (-414.819, d8, None),
        (135.589, 7.05, 1.67003),
        (-26.431, 1.01, 1.80518),  # 10
        (-91.828, 0.28, None),
        (34.838, 6.34, 1.61375),
        (131.591, 30.37, None),
        (291.464, 2.77, 1.834),
        (-97.825, 6.31, None),  # 15
        (-24.343, 1.06, 1.7725),
        (-75.409, 0.1, None),
        (168.973, 3.89, 1.66755),
        (-247.956, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4836662A/embodiment-3")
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
