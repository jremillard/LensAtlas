"""Zoom lens, 11 elements, 48.32 mm, f/2.8. Optiland 0.7.1.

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
    (136.9, 4.3, 1.8044),  # 1
    (493.22, 0.1, None),
    (102.53, 2.3, 1.7995),
    (23.1, 10.36, None),
    (-191.0, 1.9, 1.6127),  # 5
    (38.98, 1.58, None),
    (35.87, 4.9, 1.8044),
    (490.18, 0.8, None),
    (52.693, 3.2, 1.6968),
    (-150.595, 2.7, None),  # 10
    (32.996, 6.95, 1.6968),
    (-25.5, 3.51, 1.7432),
    (-109.82, 2.57, None),
    (-38.396, 1.93, 1.7495),
    (39.54, 1.8, None),  # 15
    (226.35, 1.69, 1.80518),
    (40.176, 1.79, None),
    (-89.4, 2.31, 1.6779),
    (-34.09, 0.1, None),
    (208.858, 3.8, 1.51633),  # 20
    (-26.8, 51.14295, None),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4662723A/example-1")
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
