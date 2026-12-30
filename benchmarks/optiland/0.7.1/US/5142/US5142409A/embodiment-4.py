"""Ultraviolet microscope objective, 10x, NA 0.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.25  # um
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (-0.706, 0.105, 1.50745),  # 1
    (-0.962, 0.011, None),
    (1.963, 0.21, 1.4673),
    (-1.696, 1.088, None),
    (-48.894, 0.07, 1.50745),  # 5
    (0.493, 0.21, 1.4673),
    (-2.84, 0.035, None),
    (6.42, 0.07, 1.50745),
    (0.451, 0.249, 1.4673),
    (-0.468, 0.07, 1.50745),  # 10
    (3.479, 0.007, None),
    (0.603, 0.488, 1.4673),
    (-8.339, 0.007, None),
    (0.511, 0.477, 1.50745),
    (0.235, 0.049, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5142409A/embodiment-4")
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
out["bf"] = None  # this program cannot calculate it
print(json.dumps(out))
