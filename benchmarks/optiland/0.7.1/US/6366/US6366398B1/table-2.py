"""Microscope objective for the lowest powers, 1x, NA 0.05, with an auxiliary lens behind the revolver. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (-99.025, 17.0, 1.787971),  # 1
    (-63.626, 0.2, None),
    (29.009, 16.0, 1.65844),
    (-41.406, 2.5, 1.749501),
    (307.446, 6.3, None),  # 5
    (-148.037, 2.4, 1.651599),
    (20.35, 110.4, None),
    (-230.781, 4.0, 1.622801),
    (-31.106, 2.0, 1.749501),
    (-54.724, -1252531.0, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6366398B1/table-2")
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
