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
    (30.24, 3.95, 1.7162),  # 1
    (66.69, 0.38, None),
    (21.79, 2.47, 1.6413),
    (25.38, 0.33, None),
    (27.98, 3.17, 1.7462),  # 5
    (16.55, 8.09, None),
    (INF, 12.14, None),
    (-23.85, 1.71, 1.551),
    (175.65, 0.01, None),
    (175.65, 5.44, 1.5187),  # 10
    (-48.49, 0.27, None),
    (-128.11, 4.43, 1.7162),
    (-33.44, 91.1682, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6101049A/embodiment-2")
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
