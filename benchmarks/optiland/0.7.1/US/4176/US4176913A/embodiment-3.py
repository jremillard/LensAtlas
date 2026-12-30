"""Camera lens, 11 elements, 200 mm, f/2. Optiland 0.7.1.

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
    (380.0, 10.5, 1.62041),  # 1
    (-638.0, 0.3, None),
    (115.0, 15.5, 1.50032),
    (-939.0, 1.8, None),
    (-498.693, 5.0, 1.75692),  # 5
    (230.784, 1.0, None),
    (175.0, 11.0, 1.50032),
    (5631.099, 36.739, None),
    (-384.0, 7.5, 1.79504),
    (-127.0, 2.6, 1.4645),  # 10
    (269.0, 21.4, None),
    (-164.945, 3.4, 1.4645),
    (69.014, 21.791, None),
    (170.0, 6.5, 1.6935),
    (-131.7, 2.0, None),  # 15
    (-205.621, 2.0, 1.59507),
    (64.2, 11.0, 1.6968),
    (-194.1, 22.0, None),
    (-127.991, 3.0, 1.4645),
    (-258.054, 64.060136, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4176913A/embodiment-3")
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
