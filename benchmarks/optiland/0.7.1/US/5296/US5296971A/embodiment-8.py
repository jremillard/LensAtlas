"""Endoscope objective, 4 elements, 1 mm, f/3.471. Optiland 0.7.1.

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
    (INF, 0.3322, 1.883),  # 1
    (0.6118, 0.4124, None),
    (1.7056, 1.0839, 1.72916),
    (-1.2065, 0.0874, None),
    (INF, 0.3497, 1.52287),  # 5
    (INF, 0.0262, None),
    (INF, 0.542, 1.52),
    (INF, 0.0874, None),
    (1.8617, 0.7877, 1.618),
    (-0.8469, 0.175, 1.84666),  # 10
    (-3.5174, 0.0874, None),
    (INF, 0.3497, 1.52287),
    (INF, 0.3058, None),
    (INF, 0.8741, 1.51633),
    (INF, -0.09421939, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5296971A/embodiment-8")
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
