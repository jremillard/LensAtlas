"""Zoom lens, 17 elements, 11.272 mm, f/1.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.56  # no value depends on it

ROWS = [  # radius, thickness, index
    (110.124, 2.64, 1.80518),  # 1
    (48.003, 9.91, 1.51633),
    (-156.161, 0.15, None),
    (44.569, 6.7, 1.60311),
    (278.099, 1.05, None),  # 5
    (359.238, 1.25, 1.7725),
    (19.227, 5.12, None),
    (-24.902, 1.1, 1.6968),
    (20.535, 3.23, 1.84666),
    (596.677, 33.85, None),  # 10
    (-153.402, 1.65, 1.4059),
    (INF, 1.3, 1.72),
    (89.127, 1.84, None),
    (INF, 1.0, None),
    (100.795, 3.05, 1.6968),  # 15
    (-65.273, 0.1, None),
    (36.874, 3.9, 1.6968),
    (-87.762, 1.65, None),
    (-35.086, 2.62, 1.84666),
    (-111.432, 0.1, None),  # 20
    (124.614, 4.32, 1.62299),
    (-56.676, 19.22, None),
    (13.35, 3.6, 1.509),
    (INF, 2.57, 1.84666),
    (10.8, 2.37, None),  # 25
    (-2269.745, 2.55, 1.53172),
    (-41.029, 0.1, None),
    (12.531, 5.84, 1.64328),
    (-254.122, 3.29, None),
    (INF, 6.0, 1.51633),  # 30
    (INF, -0.005395404, None),  # 31
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4871240A/embodiment-4-11-mm")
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
