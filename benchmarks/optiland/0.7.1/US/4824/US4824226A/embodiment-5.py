"""Zoom lens, 14 elements, 9.25 to 52.5 mm, f/1.65 to 2.09. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 19
EPD = 0.46  # no value depends on it

POSITIONS = {  # d5, d10, d12, d33
    1: (1.0, 24.338, 1.593, -0.095686),
    2: (13.582, 10.035, 3.27, -0.010157),
    3: (21.27, 4.117, 1.5, -0.006932),
}


def rows(d5, d10, d12, d33):
    """Surfaces 1 to 33: radius, thickness, index."""
    return [
        (109.121, 1.3, 1.80518),  # 1
        (36.381, 5.5, 1.5168),
        (-65.769, 0.1, None),
        (26.675, 3.3, 1.713),
        (74.031, d5, None),  # 5
        (237.534, 0.9, 1.7725),
        (12.54, 2.6, None),
        (-15.531, 0.8, 1.713),
        (15.531, 2.8, 1.80518),
        (-148.159, d10, None),  # 10
        (-19.151, 0.9, 1.805),
        (-148.939, d12, None),
        (-570.288, 3.3, 1.67),
        (-20.637, 0.1, None),
        (45.6, 3.0, 1.691),  # 15
        (-45.6, 0.2, None),
        (INF, 5.0, 1.5168),
        (INF, 1.5, None),
        (INF, 2.5, None),
        (24.367, 2.8, 1.713),  # 20
        (77.721, 1.9, None),
        (-20.763, 0.8, 1.80518),
        (-83.348, 8.0, None),
        (INF, 3.0, 1.691),
        (-24.818, 0.3, None),  # 25
        (23.681, 0.95, 1.80518),
        (12.381, 3.2, None),
        (19.858, 3.3, 1.691),
        (-118.11103, 11.097, None),
        (INF, 3.6, 1.5168),  # 30
        (INF, 1.65, None),
        (INF, 1.35, 1.517),
        (INF, d33, None),  # 33
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4824226A/embodiment-5")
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
