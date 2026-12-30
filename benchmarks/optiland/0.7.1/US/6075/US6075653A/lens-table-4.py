"""Zoom projection lens at its long end, 13 elements, 72 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (101.925, 5.8, 1.7552),  # 1
    (-287.915, 0.2, None),
    (146.852, 2.0, 1.48749),
    (31.448, 7.6, None),
    (-54.889, 2.0, 1.65844),  # 5
    (242.854, 4.618, None),
    (110.203, 7.1, 1.717),
    (-28.737, 2.0, 1.84666),
    (-57.608, 1.3, None),
    (41.776, 6.0, 1.7859),  # 10
    (64.07, 3.7, None),
    (INF, 24.156, None),
    (156.591, 4.5, 1.84666),
    (-62.138, 2.0, 1.60342),
    (53.076, 4.8, None),  # 15
    (-39.409, 2.0, 1.58144),
    (379.803, 2.554, None),
    (-118.046, 2.0, 1.84666),
    (53.22, 11.6, 1.48749),
    (-45.326, 0.2, None),  # 20
    (198.754, 7.6, 1.62041),
    (-105.994, 0.2, None),
    (95.7, 10.7, 1.72342),
    (-117.863, 49.06901, None),  # 24
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6075653A/lens-table-4")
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
