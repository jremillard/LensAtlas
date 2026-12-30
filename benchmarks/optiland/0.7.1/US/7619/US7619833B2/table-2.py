"""Projection lens, 15 elements, 15.93 mm, f/2.29. Optiland 0.7.1.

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
    (54.126, 3.09, 1.5168),  # 1
    (407.176, 1.18, None),
    (34.937, 1.2, 1.80518),
    (11.134, 4.93, None),
    (360.911, 1.2, 1.8042),  # 5
    (22.952, 3.11, None),
    (-38.666, 1.8, 1.8042),
    (35.034, 6.53, 1.61293),
    (-23.535, 0.2, None),
    (-815.522, 5.1, 1.80518),  # 10
    (-42.399, 3.69, None),
    (-20.797, 3.94, 1.497),
    (-17.121, 27.57, None),
    (-44.973, 3.01, 1.497),
    (-21.86, 0.2, None),  # 15
    (-518.124, 3.38, 1.8042),
    (-51.115, 2.72, None),
    (-18.132, 1.0, 1.8045),
    (24.995, 5.67, 1.62004),
    (-39.878, 0.2, None),  # 20
    (59.652, 6.1, 1.497),
    (-22.8, 0.2, None),
    (55.783, 1.2, 1.8061),
    (17.773, 7.07, 1.48749),
    (-115.984, 34.0, None),  # 25
    (-100.0, 3.0, 1.7725),
    (-44.0, 0.63, None),
    (INF, 3.0, 1.48745),
    (INF, 0.6151996, None),  # 29
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7619833B2/table-2")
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
