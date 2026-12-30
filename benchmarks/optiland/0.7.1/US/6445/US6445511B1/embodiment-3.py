"""Telephoto lens, 10 elements, 1 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (0.3784, 0.05211, 1.48749),  # 1
    (-7.9197, 0.00218, None),
    (0.2384, 0.06301, 1.497),
    (-4.3965, 0.01516, 1.65412),
    (0.4633, 0.00095, None),  # 5
    (0.1977, 0.03477, 1.58144),
    (0.1347, 0.05212, None),
    (1.2778, 0.02369, 1.80518),
    (-0.8199, 0.01421, 1.816),
    (0.3148, 0.10896, None),  # 10
    (INF, 0.06083, None),
    (-0.3859, 0.02762, 1.71736),
    (0.3859, 0.03463, 1.804),
    (-0.7449, 0.02951, None),
    (0.905, 0.02823, 1.80518),  # 15
    (0.3313, 0.04737, 1.74),
    (-0.7742, 0.4594, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6445511B1/embodiment-3")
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
