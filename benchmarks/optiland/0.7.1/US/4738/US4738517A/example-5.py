"""Copying lens, 8 elements, 100 mm, f/10. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (21.692, 5.85, 1.741),  # 1
    (27.904, 0.187, None),
    (16.995, 2.001, 1.71736),
    (13.971, 5.756, None),
    (96.909, 2.135, 1.4645),  # 5
    (-137.731, 2.992, 1.66755),
    (360.391, 3.107, None),
    (INF, 3.107, None),
    (-360.391, 2.992, 1.66755),
    (137.731, 2.135, 1.4645),  # 10
    (-96.909, 5.756, None),
    (-13.971, 2.001, 1.71736),
    (-16.995, 0.187, None),
    (-27.904, 5.85, 1.741),
    (-21.692, 176.349085, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4738517A/example-5")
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
