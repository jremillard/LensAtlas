"""Telephoto lens, 17 elements, 292.32 mm, f/4.01. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (259.889, 6.34, 1.48749),  # 1
    (-573.469, 23.0, None),
    (59.198, 12.89, 1.497),
    (-598.39, 0.1, None),
    (-1538.065, 2.0, 1.83481),  # 5
    (159.68, 40.0, None),
    (47.697, 2.0, 1.79952),
    (30.97, 8.18, 1.43875),
    (4914.671, 1.6, None),
    (130.449, 5.39, 1.7552),  # 10
    (-61.733, 2.0, 1.91082),
    (149.01, 2.36, None),
    (INF, 1.81, None),
    (-377.736, 1.5, 1.79952),
    (575.945, 8.25, None),  # 15
    (INF, 6.0, None),
    (368.821, 2.2, 1.84666),
    (-118.108, 0.1, None),
    (-109.311, 0.9, 1.80139),
    (41.551, 28.18, None),  # 20
    (39.876, 1.0, 1.92286),
    (23.568, 5.08, 1.61272),
    (-175.976, 0.1, None),
    (INF, 3.0, None),
    (152.12, 2.69, 1.84666),  # 25
    (-65.35, 0.1, None),
    (-240.179, 0.9, 1.804),
    (29.838, 5.04, None),
    (-26.216, 0.8, 1.618),
    (44.073, 3.3, None),  # 30
    (72.691, 3.85, 1.72342),
    (-66.348, 6.31, None),
    (52.0, 5.5, 1.52249),
    (-90.04, 35.995576, None),  # 34
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9547161B2/example-1")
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
