"""Projection lens, 14 elements, 15.6 mm, f/2.29. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15  # not given in the patent
EPD = 0.78  # no value depends on it

ROWS = [  # radius, thickness, index
    (49.868, 2.72, 1.6968),  # 1
    (144.658, 0.2, None),
    (36.327, 1.2, 1.84666),
    (14.203, 4.05, None),
    (102.552, 1.2, 1.62041),  # 5
    (14.652, 10.68, None),
    (194.062, 2.5, 1.7725),
    (33.926, 2.66, None),
    (-191.41, 4.5, 1.80518),
    (-26.231, 0.2, None),  # 10
    (167.941, 3.5, 1.80518),
    (-748.76, 3.78, None),
    (-24.088, 4.6, 1.48749),
    (-17.558, 17.43, None),
    (-183.652, 3.49, 1.48749),  # 15
    (-20.557, 2.49, None),
    (-17.212, 2.07, 1.697),
    (21.513, 6.67, 1.48749),
    (-33.387, 0.48, None),
    (40.968, 6.7, 1.497),  # 20
    (-25.427, 0.2, None),
    (44.282, 1.2, 1.834),
    (16.377, 5.97, 1.48749),
    (80.263, 34.0, None),
    (35.0, 20.0, 1.6968),  # 25
    (INF, 0.63, None),
    (INF, 3.0, 1.48745),
    (INF, 0.6062901, None),  # 28
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7619833B2/table-13")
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
