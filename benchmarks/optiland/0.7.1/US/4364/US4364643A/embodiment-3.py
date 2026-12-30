"""Camera lens, 7 elements, 1 mm, f/1.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (0.82369, 0.11817, 1.788),  # 1
    (5.9679, 0.00291, None),
    (0.54669, 0.08638, 1.788),
    (0.85236, 0.03547, None),
    (1.68536, 0.04456, 1.6668),  # 5
    (0.35451, 0.31189, None),
    (-0.36419, 0.03293, 1.80518),
    (-31.3634, 0.14015, 1.7725),
    (-0.58732, 0.00291, None),
    (-3.94968, 0.10073, 1.863),  # 10
    (-0.72005, 0.00291, None),
    (2.37377, 0.06199, 1.7725),
    (-4.76363, 0.707699, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4364643A/embodiment-3")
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
