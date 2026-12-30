"""Wide-angle lens, 6 elements, 1.49 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.074  # no value depends on it

ROWS = [  # radius, thickness, index
    (44.642857, 0.9, 1.729),  # 1
    (3.475605, 2.665, None),
    (57.741676, 0.8, 1.804),
    (4.872857, 0.686, None),
    (16.295967, 4.5, 1.847),  # 5
    (-16.295967, 5.587, None),
    (15.396205, 1.212, 1.619),
    (-8.830435, -0.064, None),
    (INF, 0.247, None),
    (5.586419, 3.04, 1.729),  # 10
    (-3.08642, 0.01, None),
    (-3.08642, 2.105, 1.847),
    (-28.881458, 0.5, None),
    (INF, 0.15, 1.517),
    (INF, 0.5, None),  # 15
    (INF, 0.3, 1.517),
    (INF, 1.358, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8456763B2/example-2")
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
