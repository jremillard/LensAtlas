"""Reproduction lens, 6 elements, 100 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 7
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (30.29, 4.54, 1.7162),  # 1
    (66.21, 0.27, None),
    (21.77, 3.35, 1.6413),
    (25.52, 0.43, None),
    (28.11, 1.73, 1.7231),  # 5
    (16.64, 9.28, None),
    (INF, 11.1, None),
    (-23.99, 1.54, 1.551),
    (175.71, 0.02, None),
    (175.71, 4.83, 1.5187),  # 10
    (-48.58, 0.27, None),
    (-126.46, 5.04, 1.7162),
    (-33.52, 96.9748, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6101049A/embodiment-1")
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
