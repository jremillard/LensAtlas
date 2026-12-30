"""Telephoto lens, 10 elements, 1000 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (1930.696, 93.727, 1.48605),  # 1
    (-1985.752, 157.321, None),
    (2169.018, 87.478, 1.48605),
    (-945.731, 3.537, None),
    (-917.788, 24.994, 1.697),  # 5
    (3781.912, 44.989, None),
    (-1209.273, 24.994, 1.697),
    (173343.0, 1.499, None),
    (914.125, 87.478, 1.48605),
    (-2319.675, 778.803, None),  # 10
    (INF, 78.869, None),
    (396.283, 42.763, 1.48605),
    (-523.51, 9.781, None),
    (-444.264, 19.995, 1.697),
    (-4227.905, 30.275, None),  # 15
    (-3374.885, 19.995, 1.697),
    (812.577, 9.668, None),
    (334.555, 42.764, 1.48605),
    (-699.814, 225.937, None),
    (-249.564, 12.544, 1.697),  # 20
    (2177.73, 44.148, None),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4929071A/table-ii")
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
