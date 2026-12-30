"""Telephoto lens, 8 elements, 300 mm, f/5.6. Optiland 0.7.1.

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
    (95.018, 2.94, 1.72916),  # 1
    (241.595, 0.03, None),
    (98.919, 5.39, 1.65844),
    (-185.588, 0.0, None),
    (-191.57, 1.93, 1.72047),  # 5
    (117.945, 83.85, None),
    (222.203, 1.55, 1.53172),
    (90.0, 2.0, 1.53256),
    (-94.513, 0.33, None),
    (-119.241, 2.0, 1.755),  # 10
    (67.571, 17.5, None),
    (-31.384, 1.78, 1.58267),
    (-37.475, 0.01, None),
    (115.875, 3.01, 1.757),
    (-591.888, 135.48802, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4974950A/example-9")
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
