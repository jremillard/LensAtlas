"""Compact zoom lens for 35 mm film, f = 36.2 to 53 mm. Optiland 0.7.1.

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

POSITIONS = {  # d2, d4, d8, d12
    1: (7.228, 1.558, 15.366, 4.1),
    2: (1.913, 1.558, 13.534, 16.614),
    3: (4.362, 1.558, 14.109, 10.378),
}


def rows(d2, d4, d8, d12):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (-32.554, 1.3, 1.59142),  # 1
        (55.013, d2, None),
        (113.511, 2.7, 1.77621),
        (-31.761, d4, None),
        (12.136, 3.7, 1.48914),  # 5
        (-29.225, 1.0, 1.65222),
        (38.755, 3.348, None),
        (INF, d8, None),
        (-8.541, 1.2, 1.71615),
        (-14.147, 0.2, None),  # 10
        (310.334, 4.4, 1.57829),
        (-48.348, d12, None),
        (INF, 6.909, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5268792A/embodiment-14")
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
