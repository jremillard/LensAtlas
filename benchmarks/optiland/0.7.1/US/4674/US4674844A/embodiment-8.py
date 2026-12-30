"""Endoscope objective, 5 elements, 1 mm, f/3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (4.6673, 0.3333, 1.883),  # 1
    (0.864, 0.5867, None),
    (INF, 0.6667, 1.53172),
    (INF, 0.5333, None),
    (2.6013, 0.9533, 1.741),  # 5
    (-2.6013, 0.0667, None),
    (INF, 0.0667, None),
    (1.7973, 0.7, 1.51633),
    (-0.964, 0.3333, 1.80518),
    (-1.558, 0.4667, None),  # 10
    (-0.8967, 0.3333, 1.76182),
    (-1.7693, 0.42, None),
    (INF, 0.6667, 1.51633),
    (INF, -0.05455105, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4674844A/embodiment-8")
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
