"""Petzval lens, f/2, corrected for three colors. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (2.066, 0.094, 1.48794),  # 1
    (-1.933, 0.156, None),
    (4.568, 0.087, 1.48794),
    (-1.026, 0.004, None),
    (-0.991, 0.037, 1.6998),  # 5
    (24.483, 0.033, None),
    (-1.339, 0.037, 1.6998),
    (63.427, 0.001, None),
    (0.85, 0.087, 1.48794),
    (-5.545, 0.873, None),  # 10
    (0.422, 0.05, 1.48794),
    (-0.555, 0.01, None),
    (-0.473, 0.025, 1.6998),
    (-5.724, 0.032, None),
    (-2.021, 0.025, 1.6998),  # 15
    (0.969, 0.001, None),
    (0.34, 0.05, 1.48794),
    (-0.798, 0.249, None),
    (-0.252, 0.025, 1.6998),
    (5.189, 0.01563094, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4790637A/fig-29")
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
