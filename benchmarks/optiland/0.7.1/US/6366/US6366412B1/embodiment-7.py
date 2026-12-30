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
    (31.56, 5.99, 1.7598),  # 1
    (119.92, 0.75, None),
    (40.83, 4.88, 1.4985),
    (INF, 0.0, None),
    (INF, 1.49, 1.658),  # 5
    (24.14, 12.17, None),
    (INF, 10.94, None),
    (-16.37, 1.46, 1.658),
    (-119.24, 0.0, None),
    (-119.24, 6.59, 1.4985),  # 10
    (-23.56, 0.69, None),
    (-106.39, 5.18, 1.7992),
    (-34.85, 145.404, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6366412B1/embodiment-7")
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
