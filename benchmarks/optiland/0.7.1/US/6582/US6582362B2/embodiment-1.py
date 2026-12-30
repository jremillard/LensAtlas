"""Endoscope objective, 7 elements, 1.01 mm, f/12.29. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 0.1621, 1.883),  # 1
    (0.4866, 0.4764, None),
    (2.6185, 1.1178, 1.72916),
    (-1.033, 0.0322, None),
    (INF, 0.0, None),  # 5
    (INF, 0.054, 1.74),
    (INF, 0.0178, 1.62),
    (-1.8909, 0.1351, 1.56384),
    (1.8909, 0.0178, 1.62),
    (INF, 0.054, 1.74),  # 10
    (INF, 0.0162, None),
    (INF, 0.2161, 1.52287),
    (INF, 0.0162, None),
    (INF, 0.335, 1.51399),
    (INF, 0.3241, None),  # 15
    (4.1441, 0.7982, 1.72916),
    (-0.8104, 0.1719, 1.80518),
    (-116.1002, 0.0614, None),
    (INF, 0.2161, 1.52287),
    (INF, 0.5272, None),  # 20
    (INF, 0.3782, 1.51633),
    (INF, 0.7675, 1.52287),
    (INF, 0.02224025, None),  # 23
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6582362B2/embodiment-1")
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
