"""Lens, 10 elements, 33 mm, f/4.55. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (56.1478, 2.0145, 1.7847),  # 1
    (-34.5217, 0.2319, None),
    (-20.4667, 0.571, 1.673),
    (11.1699, 2.1594, None),
    (11.6243, 2.3304, 1.618),  # 5
    (-22.1368, 5.3942, None),
    (INF, 1.7826, None),
    (-7.2139, 1.0087, 1.65412),
    (34.7652, 0.6, None),
    (-23.9472, 1.3188, 1.497),  # 10
    (-9.2081, 0.0435, None),
    (40.287, 2.942, 1.618),
    (-11.8852, 3.1821, None),
    (51.8174, 1.4493, 1.80518),
    (-51.8174, 1.2319, None),  # 15
    (-46.8435, 0.15, 1.8044),
    (8.0, 0.7225, 1.8044),
    (14.2038, 2.087, None),
    (15.7562, 2.087, 1.48749),
    (55.9333, 24.5278, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11415784B2/example-2")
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
