"""Projection lens, 6 elements, 24.53 mm. Optiland 0.7.1.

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
    (INF, 2.69027, 1.5168),  # 1
    (-94.312, 0.20001, None),
    (310.2722, 2.2, 1.72),
    (16.6177, 18.75456, None),
    (43.84, 3.26017, 1.834),  # 5
    (-709.2963, 10.10445, None),
    (22.1592, 4.16703, 1.7725),
    (-72.8366, 2.2105, None),
    (-39.9606, 4.99996, 1.80518),
    (17.1344, 1.10324, None),  # 10
    (47.7801, 2.31596, 1.8042),
    (-30.4603, 30.898609, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6404564B1/embodiment-3")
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
