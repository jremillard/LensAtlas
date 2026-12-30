"""Camera lens, 8 elements, 13.5 mm, f/1.4. Optiland 0.7.1.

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
    (55.86, 3.5, 1.80518),  # 1
    (9208.8, 0.15, None),
    (29.57, 1.9, 1.6968),
    (11.11, 25.15, None),
    (-22.45, 1.9, 1.53113),  # 5
    (15.97, 3.5, 1.804),
    (42.79, 4.5, None),
    (INF, 1.2, None),
    (-193.19, 3.8, 1.6968),
    (-23.68, 0.15, None),  # 10
    (47.69, 6.0, 1.60311),
    (-15.6, 2.5, 1.84666),
    (-48.83, 4.76, None),
    (34.73, 3.6, 1.713),
    (-116.78, 14.0, None),  # 15
    (INF, 5.4, 1.51633),
    (INF, 6.124648, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4856881A/example-6")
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
