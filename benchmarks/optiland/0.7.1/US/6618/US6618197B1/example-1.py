"""Telephoto lens, 14 elements, 295.675 mm, f/4.1. Optiland 0.7.1.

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
    (194.045, 9.4, 1.48749),  # 1
    (-176.294, 1.0, None),
    (114.139, 7.0, 1.497),
    (1268.615, 4.0, None),
    (-211.271, 3.5, 1.8061),  # 5
    (355.266, 45.0, None),
    (91.406, 6.7, 1.497),
    (-407.543, 0.3, None),
    (56.692, 3.0, 1.6398),
    (44.685, 22.0, None),  # 10
    (434.773, 2.7, 1.80518),
    (-319.992, 2.0, 1.6968),
    (76.33, 30.0, None),
    (59.007, 1.6, 1.84666),
    (28.192, 6.2, 1.6393),  # 15
    (-384.756, 2.0, None),
    (59.836, 4.0, 1.80518),
    (-107.963, 1.5, 1.6968),
    (27.733, 5.3, None),
    (-60.208, 1.5, 1.7725),  # 20
    (98.283, 1.5, None),
    (54.09, 8.0, 1.6968),
    (-38.97, 1.8, 1.834),
    (-93.113, 79.999624, None),  # 24
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6618197B1/example-1")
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
