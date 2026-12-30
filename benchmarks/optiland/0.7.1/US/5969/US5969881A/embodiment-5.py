"""Zoom lens, 7 elements, 28.8 to 54.4 mm, f/4.1 to 5.77. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d15
    1: (24.105, 36.08343),
    2: (10.83, 43.084556),
    3: (1.2, 52.681987),
}


def rows(d6, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (19.709, 1.4, 1.67003),  # 1
        (13.415, 6.1, None),
        (-84.968, 1.2, 1.744),
        (33.154, 1.1, None),
        (24.36, 3.2, 1.70055),  # 5
        (134.933, d6, None),
        (INF, 1.0, None),
        (81.954, 2.4, 1.6968),
        (-41.665, 0.15, None),
        (16.125, 3.5, 1.6228),  # 10
        (65.08, 2.3, None),
        (-49.981, 4.0, 1.80518),
        (18.527, 2.0, None),
        (-109.252, 2.0, 1.6398),
        (-17.978, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5969881A/embodiment-5")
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
