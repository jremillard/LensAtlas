"""Collimating lens for a small display, 12.7 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.64  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 12.7, None),  # 1
    (22.6761, 2.54, 1.59),
    (-74.9521, 0.127, None),
    (12.1445, 4.96095, 1.59),
    (284.9839, 0.6780784, None),  # 5
    (-26.11806, 2.442083, 1.71),
    (8.17499, 6.442964, 1.511),
    (-12.78966, 0.9874504, None),
    (7.569962, 2.54, 1.59),
    (13.6906, 2.078355, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5386312A/table-1")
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
