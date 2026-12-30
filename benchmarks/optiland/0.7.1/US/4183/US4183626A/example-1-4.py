"""Telephoto lens, 9 elements, 1000 mm, f/8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (578.008, 15.874, 1.60311),  # 1
    (-7066.554, 0.937, None),
    (315.448, 23.201, 1.55232),
    (-546.623, 11.013, 1.52944),
    (396.609, 0.937, None),  # 5
    (234.813, 21.003, 1.55232),
    (-606.08, 10.31, 1.52944),
    (366.945, 56.213, None),
    (2232.155, 12.944, 1.6425),
    (-361.749, 8.904, 1.6134),  # 10
    (181.98, 239.022, None),
    (-1815.223, 10.257, 1.58267),
    (24920.426, 19.404, 1.69895),
    (-719.289, 480.735, None),
    (INF, 6.106, 1.52249),  # 15
    (INF, 0.1090346, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4183626A/example-1-4")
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
