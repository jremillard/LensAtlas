"""Zoom lens, 15 elements, 25.5 to 125 mm, f/3.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d12, d13, d17, d23, d27
    1: (0.5, 29.37, 4.79, 16.63, 0.54, 39.43445),
    2: (8.08, 21.73, 0.01, 10.71, 11.28, 39.57639),
    3: (26.28, 3.8, 6.22, 2.08, 13.44, 39.5071),
    4: (29.6, 0.43, 0.01, 0.4, 21.38, 39.52411),
}


def rows(d5, d12, d13, d17, d23, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (445.579, 3.5, 1.847),  # 1
        (46.817, 9.7, 1.806),
        (-323.931, 0.15, None),
        (44.318, 6.0, 1.827),
        (98.638, d5, None),  # 5
        (152.122, 2.0, 1.84),
        (16.665, 8.4, None),
        (-66.642, 2.0, 1.84),
        (58.409, 0.5, None),
        (32.864, 7.7, 1.733),  # 10
        (-30.877, 2.0, 1.7),
        (197.121, d12, None),
        (INF, d13, None),
        (40.025, 1.2, 1.847),
        (24.132, 1.3, None),  # 15
        (28.626, 3.3, 1.806),
        (-425.01, d17, None),
        (41.374, 2.0, 1.854),
        (28.237, 4.5, 1.732),
        (-456.281, 3.24, None),  # 20
        (-209.078, 2.49, 1.785),
        (20.252, 6.1, 1.475),
        (-38.872, d23, None),
        (-1513.366, 6.1, 1.488),
        (-26.32, 2.5, None),  # 25
        (-24.591, 2.5, 1.832),
        (-56.837, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4299454A/table-viii")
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
print(json.dumps(out))
