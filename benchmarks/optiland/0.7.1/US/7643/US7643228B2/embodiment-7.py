"""Camera lens, 12 elements, 24.5 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.4358  # um
STOP = 13
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (68.243, 3.88, 1.62),  # 1
    (252.73, 0.15, None),
    (41.127, 1.0, 1.885),
    (15.87, 7.54, None),
    (17.325, 2.68, 1.85),  # 5
    (23.812, 4.21, None),
    (24.185, 0.9, 1.8567),
    (11.353, 2.28, None),
    (40.705, 2.5, 1.8524),
    (-104.354, 0.15, None),  # 10
    (-198.801, 4.5, 1.5153),
    (30.45, 4.68, None),
    (INF, 0.15, None),
    (33.576, 5.36, 1.7891),
    (-19.804, 2.82, None),  # 15
    (-19.673, 4.0, 1.85),
    (31.003, 0.6, 1.6356),
    (134.602, 0.05, 1.5425),
    (42.978, 1.11, None),
    (-69.862, 2.46, 1.487),  # 20
    (-16.976, 0.15, None),
    (2113.644, 2.82, 1.6701),
    (-25.957, 37.989112, None),  # 23
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7643228B2/embodiment-7")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
