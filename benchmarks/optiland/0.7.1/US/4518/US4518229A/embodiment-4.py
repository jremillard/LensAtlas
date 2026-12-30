"""Telephoto lens, 9 elements, 272.39 to 295 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d13, d16
    1: (9.863, 19.0, 106.2522),
    2: (26.265, 2.598, 106.2599),
}


def rows(d8, d13, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (201.906, 16.0, 1.4952),  # 1
        (-322.669, 0.4, None),
        (127.067, 14.0, 1.4952),
        (-1580.651, 3.0, None),
        (-513.431, 3.5, 1.74),  # 5
        (332.886, 85.0, None),
        (-96.545, 3.0, 1.58913),
        (-93.081, d8, None),
        (-466.381, 5.5, 1.70055),
        (-72.443, 1.5, 1.58913),  # 10
        (385.918, 2.0, None),
        (-341.056, 1.059, 1.6779),
        (72.024, d13, None),
        (171.815, 1.6, 1.64769),
        (67.098, 6.6, 1.60311),  # 15
        (-102.033, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4518229A/embodiment-4")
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
print(json.dumps(out))
