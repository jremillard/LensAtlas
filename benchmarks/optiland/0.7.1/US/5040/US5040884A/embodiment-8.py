"""Reproduction lens, 6 elements, 43 mm, f/3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (16.49, 5.783, 1.744),  # 1
    (-9098.763, 1.0, 1.7552),
    (31.841, 0.5, None),
    (13.643, 2.494, 1.7552),
    (9.54, 3.062, None),  # 5
    (INF, 6.723, None),
    (-7.788, 1.638, 1.7552),
    (-10.063, 0.5, None),
    (-50.395, 1.0, 1.72825),
    (67.747, 5.012, 1.744),  # 10
    (-16.928, 29.906, None),
    (INF, 0.7, 1.51633),
    (INF, 1.283902, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5040884A/embodiment-8")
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
