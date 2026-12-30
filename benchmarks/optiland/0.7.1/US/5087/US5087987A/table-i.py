"""Telecentric laser scanning lens, 71 mm, F/6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (-27.309, 3.76, 1.80518),  # 1
    (-118.949, 3.78, None),
    (-44.651, 8.98, 1.7725),
    (-35.608, 0.51, None),
    (INF, 8.13, 1.7495),  # 5
    (-55.189, 0.25, None),
    (74.844, 13.53, 1.741),
    (INF, 8.65, None),
    (-175.668, 5.39, 1.80518),
    (40.287, 9.2, 1.741),  # 10
    (INF, 3.01, None),
    (INF, 4.6, 1.76182),
    (91.74, 4.7, 1.741),
    (INF, 59.51, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5087987A/table-i")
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
