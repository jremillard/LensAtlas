"""Camera lens, 8 elements, 13.4 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.67  # no value depends on it

ROWS = [  # radius, thickness, index
    (46.49, 3.2, 1.80518),  # 1
    (629.32, 0.15, None),
    (32.7, 1.9, 1.804),
    (10.93, 10.42, None),
    (-114.0, 1.8, 1.51633),  # 5
    (13.98, 4.2, 1.7725),
    (45.89, 27.23, None),
    (INF, 2.8, None),
    (-280.01, 3.8, 1.7725),
    (-40.0, 0.15, None),  # 10
    (59.76, 6.0, 1.60311),
    (-21.58, 1.9, 1.84666),
    (-88.35, 4.5, None),
    (44.45, 3.6, 1.7725),
    (-127.98, 14.0, None),  # 15
    (INF, 5.4, 1.51633),
    (INF, 8.811751, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4856881A/example-8")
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
