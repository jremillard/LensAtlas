"""Reproduction lens, 8 elements, 48.57 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (23.435, 4.14, 1.80642),  # 1
    (72.312, 0.18, None),
    (14.953, 4.53, 1.62286),
    (79.475, 1.5, 1.74618),
    (10.29, 5.94, None),  # 5
    (INF, 1.23, 1.79177),
    (9.652, 3.56, 1.79192),
    (INF, 6.68, None),
    (-12.363, 1.5, 1.67766),
    (-49.656, 4.01, 1.74679),  # 10
    (-16.771, 0.1, None),
    (-634.527, 4.66, 1.72341),
    (-31.67, 32.15173, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5568325A/embodiment-2")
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
