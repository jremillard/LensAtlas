"""Endoscope objective, 5 elements, 1 mm, f/6.79. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (16.1898, 0.4642, 1.88815),  # 1
    (0.8149, 0.6108, None),
    (8.5567, 1.124, 1.81078),
    (INF, 0.0421, None),
    (INF, 0.3665, 1.51965),  # 5
    (INF, 0.0313, None),
    (INF, 1.2339, 1.81078),
    (-1.7861, 0.1344, None),
    (3.3987, 1.2217, 1.72341),
    (-1.4184, 0.3665, 1.93429),  # 10
    (-9.6782, 1.0079, None),
    (INF, 1.67, 1.51825),
    (INF, 0.0, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8098441B2/embodiment-1")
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
