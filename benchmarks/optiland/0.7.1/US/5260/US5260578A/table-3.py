"""Scanning eyepiece 38.8 mm for a confocal microscope, UV and visible. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (-90.609, 7.0, 1.46266),  # 1
    (-41.788, 0.0, None),
    (23.266, 9.54, 1.43671),
    (-23.266, 0.0, None),
    (-28.449, 2.0, 1.46266),  # 5
    (19.287, 1.0, None),
    (23.266, 9.54, 1.43671),
    (-23.266, 1.5, None),
    (-16.113, 1.5, 1.46266),
    (22.175, 0.0, None),  # 10
    (23.266, 9.54, 1.43671),
    (-23.266, 18.23727, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5260578A/table-3")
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
