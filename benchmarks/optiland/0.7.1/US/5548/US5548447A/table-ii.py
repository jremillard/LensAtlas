"""Telephoto lens, 7 elements, 100 mm, f/4. Optiland 0.7.1.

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
    (28.778, 3.67, 1.805),  # 1
    (36.724, 0.16, None),
    (29.214, 3.53, 1.805),
    (39.889, 0.94, None),
    (66.674, 1.64, 1.67378),  # 5
    (22.917, 2.81, None),
    (53.348, 4.09, 1.805),
    (150.231, 10.85, None),
    (-53.837, 4.84, 1.805),
    (-26.648, 0.34, None),  # 10
    (-24.167, 4.09, 1.65308),
    (17746.117, 0.0, None),
    (17746.117, 6.32, 1.805),
    (-56.502, 72.944225, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5548447A/table-ii")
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
