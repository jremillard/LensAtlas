"""Viewfinder, 5 elements, 25 mm. Optiland 0.7.1.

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
    (-20.281, 1.0, 1.8023),  # 1
    (44.891, 10.88, None),
    (-27.457, 6.0, 1.5891),
    (-18.746, 0.2, None),
    (66.667, 7.0, 1.5891),  # 5
    (-43.044, 0.2, None),
    (31.928, 7.0, 1.6204),
    (-60.887, 1.0, 1.8052),
    (140.911, 3.0, None),
    (INF, 59.8, 1.6825),  # 10
    (INF, 0.5, None),
    (INF, 5.7, 1.575),
    (INF, 2.158277, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4614409A/embodiment-2")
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
