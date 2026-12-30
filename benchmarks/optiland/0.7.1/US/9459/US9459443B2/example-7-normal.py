"""Endoscope objective, 8 elements, 1 mm, f/3.787. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 0.6131, 1.883),  # 1
    (1.7879, 0.6897, None),
    (INF, 0.5749, None),
    (INF, 0.9196, 1.518),
    (INF, 0.3832, None),  # 5
    (-6.8635, 0.4598, 1.883),
    (3.5076, 0.3832, None),
    (-35.3125, 0.751, 1.92286),
    (-3.0759, 0.5044, None),
    (-8.11519, 0.4598, 1.51633),  # 10
    (-9.67274, 1.4035, None),
    (INF, 0.1533, None),
    (-10.885, 0.9043, 1.53172),
    (-1.7164, 0.3832, 2.0033),
    (-2.2765, 0.0766, None),  # 15
    (5.5291, 0.9196, 1.48749),
    (-2.1547, 0.4598, 1.92286),
    (-3.7217, 0.7231, None),
    (INF, 0.046, None),
    (INF, 0.0506, 1.53),  # 20
    (INF, 5.5298, 1.72916),
    (INF, 0.0153, 1.51),
    (INF, 0.7663, 1.61062),
    (INF, 0.3065, None),  # 24
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9459443B2/example-7-normal")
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
