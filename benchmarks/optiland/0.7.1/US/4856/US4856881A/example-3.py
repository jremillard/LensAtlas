"""Photographic lens, 8 elements, 13.3 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.66  # no value depends on it

ROWS = [  # radius, thickness, index
    (53.37, 3.7, 1.80518),  # 1
    (-1299.57, 0.15, None),
    (47.17, 1.9, 1.804),
    (15.07, 20.92, None),
    (-12.68, 3.35, 1.51633),  # 5
    (-31.75, 9.94, None),
    (INF, 2.7, None),
    (-1222.08, 4.4, 1.7725),
    (-37.86, 0.15, None),
    (20.72, 4.3, 1.60311),  # 10
    (116.61, 1.69, None),
    (152.75, 1.7, 1.84666),
    (18.52, 2.17, None),
    (87.43, 3.5, 1.60311),
    (-42.45, 0.15, None),  # 15
    (19.55, 3.7, 1.60311),
    (6470.68, 14.0, None),
    (INF, 5.4, 1.51633),
    (INF, 6.141511, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4856881A/example-3")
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
