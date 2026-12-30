"""Eyepiece, 5 elements, 10.72 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.54  # no value depends on it

ROWS = [  # radius, thickness, index
    (-7.887, 1.08, 1.51742),  # 1
    (88.485, 1.65, None),
    (-24.698, 4.72, 1.834),
    (-10.503, 12.5, None),
    (-50.095, 5.3, 1.62299),  # 5
    (-17.642, 3.29, None),
    (18.391, 8.34, 1.60311),
    (-12.333, 1.0, 1.80518),
    (-25.628, 9.0, None),
    (INF, 0.0, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5969873A/numerical-example-10")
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
