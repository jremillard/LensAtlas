"""Night vision objective, 8 elements, f/1.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (93.72, 19.67, 1.7918),  # 1
    (406.77, 0.44, None),
    (61.08, 25.35, 1.8017),
    (-202.4, 3.06, 1.9276),
    (38.54, 18.14, None),  # 5
    (INF, 6.56, None),
    (-63.32, 4.37, 1.9276),
    (205.34, 13.33, 1.7923),
    (-197.37, 0.44, None),
    (378.53, 18.58, 1.7923),  # 10
    (-81.16, 0.44, None),
    (75.53, 17.48, 1.7162),
    (174.02, 21.94, None),
    (66.59, 21.86, 1.9276),
    (64.7, 16.82, None),  # 15
    (INF, 0.0, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4266848A/objective-fig-2")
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
