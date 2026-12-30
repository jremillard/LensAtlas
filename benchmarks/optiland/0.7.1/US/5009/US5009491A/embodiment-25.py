"""Zoom lens, 12 elements, 9.75 to 28 mm, f/1 to 1.69. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.49  # no value depends on it

POSITIONS = {  # d5, d11, d22
    1: (34.451, 1.5, 0.8016236),
    2: (16.757, 7.898, 0.8016531),
    3: (1.5, 23.742, 0.8013432),
}


def rows(d5, d11, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (-220.226, 1.2, 1.691),  # 1
        (40.648, 1.9, None),
        (-76.846, 1.2, 1.691),
        (35.765, 3.0, 1.7552),
        (609.632, d5, None),  # 5
        (175.792, 1.1, 1.80518),
        (68.334, 3.7, 1.713),
        (-40.497, 0.1, None),
        (30.884, 4.6, 1.713),
        (-47.6, 1.1, 1.80518),  # 10
        (684.894, d11, None),
        (INF, 1.5, None),
        (10.95, 5.0, 1.7725),
        (10.541, 2.5, None),
        (-31.836, 2.1, 1.7569),  # 15
        (10.543, 2.3, None),
        (311.799, 2.1, 1.713),
        (-17.104, 0.1, None),
        (17.886, 3.0, 1.713),
        (-23.997, 1.0, None),  # 20
        (INF, 8.5, 1.45851),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5009491A/embodiment-25")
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
