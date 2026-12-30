"""Endoscope objective, 4 elements, 1 mm, f/5.53. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 0.5223, 1.51633),  # 1
    (0.6521, 0.4311, None),
    (INF, 1.0793, 1.51633),
    (INF, 0.1871, None),
    (-2.8407, 0.9761, 1.883),  # 5
    (-1.712, 0.1742, None),
    (2.7683, 0.5818, 1.84666),
    (1.2503, 1.532, 1.58913),
    (-1.9698, 0.1741, None),
    (INF, 0.6093, 1.51633),  # 10
    (INF, 0.5223, None),
    (INF, 1.7409, 1.51633),
    (INF, -0.060515, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5175650A/embodiment-8")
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
