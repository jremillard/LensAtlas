"""Zoom lens, 13 elements, 14.3 mm, f/1.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.72  # no value depends on it

ROWS = [  # radius, thickness, index
    (155.86, 2.0, 1.80518),  # 1
    (56.7, 7.62, 1.60311),
    (-387.38, 0.1, None),
    (51.387, 5.87, 1.713),
    (212.5, 0.93, None),  # 5
    (325.5, 1.2, 1.691),
    (18.982, 4.67, None),
    (-38.33, 1.2, 1.7725),
    (28.608, 1.45, None),
    (31.61, 3.43, 1.80518),  # 10
    (-271.441, 41.03, None),
    (-37.63, 1.2, 1.48749),
    (472.0, 1.42, None),
    (106.775, 4.16, 1.67),
    (-36.54, 5.07, None),  # 15
    (48.35, 2.88, 1.62041),
    (2100.0, 0.1, None),
    (19.75, 5.48, 1.62041),
    (640.0, 1.76, None),
    (-109.125, 1.2, 1.80518),  # 20
    (30.5, 15.0, None),
    (22.199, 1.6, 1.80518),
    (12.059, 4.84, None),
    (17.608, 5.06, 1.713),
    (-81.262, 13.902987, None),  # 25
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4490017A/example-3")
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
