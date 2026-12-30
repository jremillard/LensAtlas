"""Zoom lens, 8 elements, 28.6 to 55 mm, f/4.1 to 5.78. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d16
    1: (24.105, 36.083092),
    2: (6.055, 47.487657),
    3: (1.2, 53.387249),
}


def rows(d6, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (25.836, 1.4, 1.66608),  # 1
        (14.249, 6.1, None),
        (-143.887, 1.2, 1.744),
        (52.864, 1.1, None),
        (23.497, 3.2, 1.70055),  # 5
        (54.106, d6, None),
        (119.215, 2.0, 1.6968),
        (-20.0, 0.5, 1.70055),
        (-49.816, 0.5, None),
        (INF, 0.5, None),  # 10
        (14.998, 3.0, 1.64769),
        (422.674, 2.3, None),
        (-46.55, 3.5, 1.80518),
        (15.876, 2.0, None),
        (-194.047, 2.0, 1.64769),  # 15
        (-19.231, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5969881A/embodiment-4")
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
