"""Endoscope objective, 9 elements, 1 mm, f/3.762. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 0.6561, 1.883),  # 1
    (1.922, 0.7557, None),
    (INF, 0.0492, None),
    (INF, 0.9841, 1.518),
    (INF, 0.1698, None),  # 5
    (-5.6263, 0.3856, 1.883),
    (3.396, 0.3075, None),
    (93.7165, 0.7666, 1.92286),
    (-3.7545, 0.7132, None),
    (-79.24365, 0.492, 1.51633),  # 10
    (INF, 1.5089, None),
    (INF, 0.0492, None),
    (-62.703, 0.8784, 1.92286),
    (-2.8707, 0.41, 2.0033),
    (8.2363, 0.0328, None),  # 15
    (INF, 0.0492, None),
    (INF, 0.7784, 1.48749),
    (-2.3726, 0.082, None),
    (3.6087, 1.2486, 1.48749),
    (-1.8711, 0.492, 1.92286),  # 20
    (-2.9189, 0.7786, None),
    (INF, 0.0492, None),
    (INF, 0.0541, 1.53),
    (INF, 5.9176, 1.72916),
    (INF, 0.0164, 1.51),  # 25
    (INF, 0.8201, 1.61062),
    (INF, 0.328, None),  # 27
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9459443B2/example-6-normal")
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
