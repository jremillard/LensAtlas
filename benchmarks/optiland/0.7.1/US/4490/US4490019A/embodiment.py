"""Symmetrical wide angle copying lens, 6 elements, 210 mm, f/5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (46.15, 19.0, 1.65844),  # 1
    (40.03, 4.11, None),
    (88.68, 2.31, 1.58921),
    (29.34, 0.38, None),
    (30.34, 8.63, 1.61117),  # 5
    (156.5, 8.03, None),
    (INF, 8.03, None),
    (-156.5, 8.63, 1.61117),
    (-30.34, 0.38, None),
    (-29.34, 2.31, 1.58921),  # 10
    (-88.68, 4.11, None),
    (-40.03, 19.0, 1.65844),
    (-46.15, 378.2227, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4490019A/embodiment")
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
