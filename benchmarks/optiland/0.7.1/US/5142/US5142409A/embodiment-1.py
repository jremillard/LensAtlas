"""Ultraviolet microscope objective, 20x, NA 0.4. Optiland 0.7.1.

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
    (-0.787, 0.167, 1.50745),  # 1
    (-1.215, 0.009, None),
    (2.216, 0.219, 1.4673),
    (-1.561, 1.224, None),
    (-1.143, 0.088, 1.50745),  # 5
    (0.511, 0.29, 1.4673),
    (-1.232, 0.047, None),
    (1.068, 0.333, 1.4673),
    (-0.513, 0.088, 1.50745),
    (0.491, 0.087, None),  # 10
    (0.477, 0.496, 1.4673),
    (-1.623, 0.022, None),
    (0.324, 0.376, 1.4673),
    (-0.175, 0.088, 1.50745),
    (0.223, 0.044, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5142409A/embodiment-1")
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
