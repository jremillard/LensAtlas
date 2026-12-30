"""Head-up display lens, 6 elements, f/0.8. Optiland 0.7.1.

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
    (132.916, 15.676, 1.5165),  # 1
    (1088.136, 16.692, None),
    (-154.232, 5.08, 1.62096),
    (-215.741, 0.29, None),
    (113.331, 21.191, 1.5165),  # 5
    (INF, 71.847, None),
    (50.157, 13.063, 1.713),
    (205.75, 2.758, None),
    (INF, 29.668, 1.80518),
    (81.543, 3.632, None),  # 10
    (INF, 2.148, 1.6204),
    (INF, 0.5943639, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4232943A/example-2")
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
