"""Telephoto lens, 7 elements, 300 mm, f/5.6. Optiland 0.7.1.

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
    (102.861, 2.9, 1.72916),  # 1
    (276.1, -0.1, None),
    (103.821, 5.19, 1.65844),
    (-181.826, -0.4, None),
    (-192.021, 3.93, 1.72047),  # 5
    (128.051, 72.86, None),
    (-200.0, 6.07, 1.53256),
    (-114.64, 8.36, None),
    (-291.075, 5.05, 1.755),
    (85.495, 15.92, None),  # 10
    (-30.811, 2.09, 1.58267),
    (-35.666, -0.0, None),
    (133.88, 2.97, 1.757),
    (-469.32, 136.21237, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4974950A/example-8")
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
