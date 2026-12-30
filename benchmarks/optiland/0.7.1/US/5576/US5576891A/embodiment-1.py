"""Zoom lens, 7 elements, 39.176 to 102.043 mm, f/4.6 to 9.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d15
    1: (17.0, 7.229472),
    2: (8.05, 32.84589),
    3: (2.5, 74.222675),
}


def rows(d9, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (20.783, 2.08, 1.73011),  # 1
        (39.742, 3.2, None),
        (-14.985, 1.5, 1.883),
        (21.145, 0.11, None),
        (21.804, 5.0, 1.60053),  # 5
        (-14.639, 0.14, None),
        (34.234, 3.47, 1.48749),
        (-23.199, 0.5, None),
        (INF, d9, None),
        (-43.387, 3.07, 1.8331),  # 10
        (-18.838, 2.1, None),
        (-16.695, 1.5, 1.82123),
        (-160.834, 3.59, None),
        (-16.807, 1.5, 1.48749),
        (-35.368, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5576891A/embodiment-1")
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
