"""Telephoto lens, 9 elements, 1000 mm, f/8. Optiland 0.7.1.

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
    (2469.077, 9.35, 1.48749),  # 1
    (-717.701, 0.43, None),
    (679.997, 12.76, 1.497),
    (-311.611, 20.87, None),
    (-254.711, 5.43, 1.7859),  # 5
    (1943.687, 0.65, None),
    (239.661, 12.76, 1.497),
    (-844.727, 220.2, None),
    (71.265, 5.1, 1.58913),
    (63.894, 33.53, None),  # 10
    (152.013, 3.4, 1.7552),
    (312.569, 2.55, 1.713),
    (103.818, 3.4, None),
    (322.125, 3.4, 1.7552),
    (-2738.831, 2.55, 1.713),  # 15
    (134.687, 254.060143, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4468099A/example-3")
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
