"""Camera lens, 8 elements, 13.3 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.67  # no value depends on it

ROWS = [  # radius, thickness, index
    (62.32, 3.7, 1.80518),  # 1
    (-238.43, 0.15, None),
    (40.86, 1.9, 1.804),
    (14.96, 15.93, None),
    (-12.5, 3.35, 1.51633),  # 5
    (-26.48, 17.23, None),
    (INF, 2.7, None),
    (318.39, 4.4, 1.7859),
    (-50.46, 0.15, None),
    (20.84, 4.3, 1.713),  # 10
    (109.22, 1.7, 1.84666),
    (17.33, 2.7, None),
    (346.12, 3.5, 1.60311),
    (-44.83, 0.15, None),
    (19.33, 3.7, 1.60311),  # 15
    (-4045.33, 14.0, None),
    (INF, 5.4, 1.51633),
    (INF, 6.1179, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4856881A/example-4")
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
