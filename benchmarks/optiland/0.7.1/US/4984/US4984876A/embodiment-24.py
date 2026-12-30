"""Zoom lens, 8 elements, 17.8 to 9.2 mm, f/1.53. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.46  # no value depends on it

POSITIONS = {  # d4, d8, d9, d17, d19
    1: (10.007, 2.7, 1.5, 1.5, 0.371236),
    2: (5.129, 7.57, 1.274, 1.726, 0.373421),
    3: (1.0, 11.7, 1.489, 1.511, 0.372817),
}


def rows(d4, d8, d9, d17, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (25.189, 1.2, 1.80518),  # 1
        (15.504, 1.2, None),
        (18.067, 3.9, 1.713),
        (-91.379, d4, None),
        (-51.627, 0.9, 1.713),  # 5
        (8.454, 1.6, None),
        (8.991, 2.2, 1.84666),
        (11.387, d8, None),
        (INF, d9, None),
        (-77.501, 2.0, 1.7725),  # 10
        (-15.466, 0.1, None),
        (8.071, 2.7, 1.7725),
        (-100.462, 0.4, None),
        (-28.78, 3.2, 1.80518),
        (6.382, 1.05, None),  # 15
        (16.154, 2.7, 1.78831),
        (-17.88, d17, None),
        (INF, 8.5, 1.5168),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4984876A/embodiment-24")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
