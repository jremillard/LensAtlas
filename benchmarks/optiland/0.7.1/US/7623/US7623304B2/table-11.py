"""Projection lens, 13 elements, 15.93 mm, f/2.29. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15  # not given in the patent
EPD = 0.8  # no value depends on it

ROWS = [  # radius, thickness, index
    (24.636, 1.2, 1.84666),  # 1
    (13.94, 5.45, None),
    (169.366, 3.53, 1.72342),
    (-49.798, 0.2, None),
    (182.654, 1.2, 1.8042),  # 5
    (15.566, 3.36, None),
    (-103.632, 1.2, 1.834),
    (42.89, 5.84, None),
    (944.127, 3.82, 1.744),
    (-35.362, 3.24, None),  # 10
    (-16.204, 3.47, 1.48749),
    (-14.941, 0.2, None),
    (61.576, 3.3, 1.84666),
    (-226.495, 24.07, None),
    (-53.054, 1.2, 1.834),  # 15
    (21.605, 4.89, 1.48749),
    (-32.029, 8.49, None),
    (42.51, 5.56, 1.5168),
    (-31.794, 0.2, None),
    (44.583, 1.2, 1.801),  # 20
    (16.572, 6.93, 1.48749),
    (-127.515, 34.0, None),
    (-100.0, 3.0, 1.7725),
    (-44.0, 0.63, None),
    (INF, 3.0, 1.48745),  # 25
    (INF, 0.6391576, None),  # 26
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7623304B2/table-11")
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
