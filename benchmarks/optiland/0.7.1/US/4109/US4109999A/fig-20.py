"""Projection objective of a slit lamp, 39 mm. Optiland 0.7.1.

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
    (38.16, 4.0, 1.62004),  # 1
    (124.26, 2.0, 1.51823),
    (18.96, 144.6, None),
    (-416.0, 3.0, 1.69895),
    (476.33, 6.8, 1.497),  # 5
    (-91.0, 0.2, None),
    (630.0, 45.0, 1.497),
    (-180.0, 0.35, None),
    (128.0, 6.4, 1.497),
    (-884.0, 0.8, None),  # 10
    (72.84, 7.5, 1.497),
    (-398.1, 2.5, 1.69895),
    (182.46, 86.46794, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4109999A/fig-20")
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
