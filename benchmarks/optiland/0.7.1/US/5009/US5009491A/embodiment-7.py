"""Zoom lens, 11 elements, 9.75 to 28 mm, f/1.54 to 2.22. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.49  # no value depends on it

POSITIONS = {  # d3, d8, d21
    1: (36.387, 0.833, 0.1568431),
    2: (17.922, 5.657, 0.156456),
    3: (2.0, 17.6, 0.1566773),
}


def rows(d3, d8, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (-78.803, 1.3, 1.6935),  # 1
        (16.497, 2.8, 1.80518),
        (30.436, d3, None),
        (833.576, 1.0, 1.80518),
        (23.464, 3.3, 1.6935),  # 5
        (-42.003, 0.1, None),
        (25.772, 2.6, 1.6935),
        (-107.21, d8, None),
        (INF, 5.0, 1.5168),
        (INF, 1.2, None),  # 10
        (INF, 1.3, None),
        (7.395, 2.1, 1.805),
        (9.984, 1.05, None),
        (97.691, 1.8, 1.7569),
        (6.697, 2.2, None),  # 15
        (-27.325, 1.5, 1.6935),
        (-14.405, 0.1, None),
        (20.645, 2.3, 1.6935),
        (-30.974, 2.0, None),
        (INF, 8.5, 1.45851),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5009491A/embodiment-7")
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
