"""Zoom lens, 7 elements, 12.3 to 29.4 mm, f/3 to 4.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.61  # no value depends on it

POSITIONS = {  # d6, d13, d15
    1: (31.505, 0.01, 13.11836),
    2: (17.243, 4.093, 13.11716),
    3: (1.5, 14.864, 13.11505),
}


def rows(d6, d13, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (30.864, 1.6, 1.713),  # 1
        (12.249, 4.0, None),
        (-96.64, 1.6, 1.713),
        (20.111, 1.2, None),
        (18.159, 3.6, 1.683),  # 5
        (781.164, d6, None),
        (13.035, 4.0, 1.691),
        (-46.363, 1.6, None),
        (INF, 2.4, None),
        (-11.8, 3.9, 1.7552),  # 10
        (11.714, 1.2, None),
        (20.092, 4.1, 1.781),
        (-14.125, d13, None),
        (INF, 15.168, 1.5168),
        (INF, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4993814A/embodiment-9")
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
