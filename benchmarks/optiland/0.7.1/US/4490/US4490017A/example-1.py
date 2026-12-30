"""Zoom lens, 15 elements, 12.9 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.64  # no value depends on it

ROWS = [  # radius, thickness, index
    (139.993, 2.0, 1.80518),  # 1
    (52.754, 7.5, 1.62041),
    (-312.4, 0.1, None),
    (47.092, 5.73, 1.713),
    (163.954, 1.96, None),  # 5
    (320.0, 1.2, 1.6968),
    (17.239, 4.48, None),
    (-52.2, 1.2, 1.734),
    (25.2, 1.82, None),
    (27.5, 2.8, 1.84666),  # 10
    (270.359, 32.92, None),
    (-30.207, 1.2, 1.48749),
    (-1381.595, 8.09, None),
    (85.349, 4.19, 1.62041),
    (-43.45, 0.1, None),  # 15
    (44.03, 3.59, 1.734),
    (-684.351, 0.1, None),
    (24.854, 2.8, 1.7725),
    (60.0, 3.31, None),
    (-65.5, 1.2, 1.84666),  # 20
    (41.418, 2.54, None),
    (23.27, 5.18, 1.55963),
    (-96.56, 1.3, None),
    (20.983, 1.5, 1.84666),
    (11.525, 6.19, None),  # 25
    (472.0, 1.49, 1.68893),
    (-106.3, 1.25, None),
    (19.696, 2.18, 1.58144),
    (74.2, 14.670466, None),  # 29
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4490017A/example-1")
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
