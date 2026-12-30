"""Projection lens, 13 elements, 15.94 mm, f/2.29. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14  # not given in the patent
EPD = 0.8  # no value depends on it

ROWS = [  # radius, thickness, index
    (69.108, 2.99, 1.5168),  # 1
    (-2683.657, 0.2, None),
    (28.808, 1.2, 1.834),
    (11.155, 6.0, None),
    (-90.818, 2.5, 1.7725),  # 5
    (28.133, 2.2, None),
    (-587.226, 1.58, 1.834),
    (13.772, 6.99, 1.7725),
    (-190.45, 2.02, None),
    (5055.671, 3.99, 1.80518),  # 10
    (-29.843, 7.08, None),
    (-21.215, 3.55, 1.497),
    (-16.947, 22.67, None),
    (100.731, 3.13, 1.62299),
    (-34.137, 1.68, None),  # 15
    (-21.403, 1.0, 1.7725),
    (18.563, 5.66, 1.56883),
    (-43.519, 4.03, None),
    (44.305, 6.21, 1.497),
    (-24.901, 0.2, None),  # 20
    (45.87, 1.2, 1.834),
    (16.296, 7.64, 1.48749),
    (-207.603, 34.63, None),
    (INF, 3.0, 1.48745),
    (INF, 0.6460773, None),  # 25
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7619833B2/table-9")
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
