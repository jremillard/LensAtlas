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
    (-0.884, 0.221, 1.50745),  # 1
    (-1.536, 0.012, None),
    (2.283, 0.291, 1.4673),
    (-1.721, 1.566, None),
    (-0.851, 0.116, 1.50745),  # 5
    (0.599, 0.384, 1.4673),
    (-1.233, 0.061, None),
    (1.905, 0.116, 1.50745),
    (0.489, 0.442, 1.4673),
    (-0.528, 0.116, 1.50745),  # 10
    (5.352, 0.012, None),
    (0.692, 0.233, 1.4673),
    (-2.107, 0.006, None),
    (0.49, 0.494, 1.4673),
    (-0.299, 0.116, 1.50745),  # 15
    (0.267, 0.058, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5142409A/embodiment-3")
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
