"""Telephoto lens, 10 elements, 200 mm, f/2.8. Optiland 0.7.1.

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
    (142.414, 8.84, 1.48749),  # 1
    (-297.975, 0.2, None),
    (47.426, 11.74, 1.56907),
    (155.076, 0.5, None),
    (45.365, 7.08, 1.56907),  # 5
    (80.705, 2.0, None),
    (142.66, 2.5, 1.62588),
    (29.214, 24.11, None),
    (373.239, 3.2, 1.783),
    (-127.548, 2.0, 1.7725),  # 10
    (63.192, 16.84, None),
    (-107.766, 2.0, 1.51633),
    (1895.17, 13.74, None),
    (-30.559, 2.0, 1.48749),
    (-34.201, 12.24, None),  # 15
    (-263.495, 3.72, 1.48749),
    (-63.294, 23.81, None),
    (82.536, 5.0, 1.48749),
    (-541.377, 55.009947, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5461513A/table-1")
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
