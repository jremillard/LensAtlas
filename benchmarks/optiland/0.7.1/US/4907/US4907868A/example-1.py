"""Telephoto lens, 12 elements, 300 mm, f/2.8. Optiland 0.7.1.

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
    (113.55, 19.44, 1.43387),  # 1
    (-334.36, 1.23, None),
    (110.16, 17.91, 1.497),
    (-280.81, 0.43, None),
    (-258.76, 5.63, 1.8061),  # 5
    (373.36, 17.98, None),
    (53.56, 6.14, 1.58913),
    (44.62, 22.54, None),
    (-200.53, 6.14, 1.80518),
    (-73.08, 2.56, 1.6134),  # 10
    (94.71, 31.38, None),
    (867.04, 5.93, 1.69895),
    (-79.27, 2.56, 1.8061),
    (217.33, 11.46, None),
    (58.7, 5.83, 1.618),  # 15
    (399.79, 13.25, None),
    (-161.69, 1.84, 1.5927),
    (63.64, 21.65, None),
    (325.29, 5.12, 1.60729),
    (-151.28, 7.34, None),  # 20
    (145.64, 5.12, 1.618),
    (-503.84, 101.908083, None),  # 22
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4907868A/example-1")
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
