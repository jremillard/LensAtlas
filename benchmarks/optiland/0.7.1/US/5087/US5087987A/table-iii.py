"""Telecentric laser scanning lens, 71 mm, F/6, second version. Optiland 0.7.1.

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
    (-27.087, 4.1, 1.80518),  # 1
    (-116.937, 3.81, None),
    (-44.651, 9.04, 1.7725),
    (-35.608, 0.4, None),
    (INF, 8.0, 1.7495),  # 5
    (-55.189, 0.26, None),
    (74.844, 10.32, 1.741),
    (INF, 8.74, None),
    (-175.668, 5.48, 1.80518),
    (42.52, 9.2, 1.741),  # 10
    (INF, 0.25, None),
    (INF, 4.6, 1.76182),
    (93.003, 4.7, 1.741),
    (INF, 65.1, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5087987A/table-iii")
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
