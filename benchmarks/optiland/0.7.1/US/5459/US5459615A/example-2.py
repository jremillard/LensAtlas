"""Camera lens, 7 elements, 6.13 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.31  # no value depends on it

ROWS = [  # radius, thickness, index
    (19.508, 1.0, 1.713),  # 1
    (4.838, 2.0, None),
    (31.435, 2.0, 1.80518),
    (80.325, 5.0, None),
    (-12.134, 2.0, 1.713),  # 5
    (-7.279, 2.0, None),
    (INF, 2.0, None),
    (-5.195, 2.5, 1.785),
    (-6.0, 0.2, None),
    (9.789, 2.3, 1.785),  # 10
    (-20.227, 0.7, None),
    (-9.415, 1.5, 1.84666),
    (13.991, 0.8, None),
    (42.13, 2.5, 1.7725),
    (-10.832, 1.0, None),  # 15
    (INF, 4.2, 1.51633),
    (INF, 6.977832, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5459615A/example-2")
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
