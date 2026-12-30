"""Petzval lens, f/3.5, corrected for four or five colors. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 1  # not given in the patent
EPD = 0.03  # no value depends on it

ROWS = [  # radius, thickness, index
    (0.342, 0.031, 1.53019),  # 1
    (-0.497, 0.006, None),
    (-1.19, 0.02, 1.65426),
    (1.465, 0.015, None),
    (-0.299, 0.02, 1.65426),  # 5
    (0.522, 0.001, None),
    (0.35, 0.028, 1.53019),
    (-0.438, 0.274, None),
    (0.508, 0.023, 1.53019),
    (-0.593, 0.016, None),  # 10
    (-0.225, 0.018, 1.65426),
    (1.483, 0.014, None),
    (0.417, 0.025, 1.53019),
    (-0.356, 0.268, None),
    (-0.241, 0.013, 1.65426),  # 15
    (2.412, 0.02615119, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4790637A/fig-27")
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
