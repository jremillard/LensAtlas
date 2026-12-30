"""Converter lens, 9 elements, -133.43 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (102.255, 3.69, 1.80518),  # 1
    (-76.294, 3.24, None),
    (-61.063, 1.2, 1.90043),
    (16.888, 10.64, 1.60342),
    (-34.524, 1.2, 1.816),  # 5
    (37.047, 0.46, None),
    (26.804, 6.35, 1.66565),
    (-95.813, 3.46, None),
    (-35.439, 1.5, 1.90043),
    (26.155, 13.21, 1.66565),  # 10
    (-37.965, 0.25, None),
    (-56.043, 1.8, 1.92286),
    (1008.919, 12.42, 1.51742),
    (-26.712, -253.970195, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11428910B2/example-6")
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
