"""Reproduction lens, 6 elements, 1 mm, f/4.5. Optiland 0.7.1.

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
    (0.476, 0.065, 1.66103),  # 1
    (1.264, 0.002, None),
    (0.238, 0.066, 1.66103),
    (0.3, 0.038, 1.72311),
    (0.166, 0.327, None),  # 5
    (-0.259, 0.038, 1.72311),
    (-0.508, 0.064, 1.66103),
    (-0.276, 0.002, None),
    (-15.407, 0.056, 1.66103),
    (-0.777, 0.912, None),  # 10
    (INF, 0.013, 1.51825),
    (INF, 0.002854826, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4943146A/example-4")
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
