"""Eyepiece, 9 elements, 26.4 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (22.0, 8.0, 1.795),  # 1
    (52.8, 3.0, 1.7015),
    (15.2, 6.9, None),
    (INF, 1.5, 1.4978),
    (52.8, 22.3, None),  # 5
    (-28.0, 2.5, 1.8052),
    (-102.0, 10.2, 1.755),
    (-30.0, 0.5, None),
    (206.5, 9.2, 1.7292),
    (-63.8, 0.5, None),  # 10
    (61.5, 7.5, 1.7292),
    (-392.0, 0.5, None),
    (30.0, 12.5, 1.5932),
    (-61.5, 2.0, 1.7174),
    (35.0, 16.793578, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11054609B2/example-1")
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
