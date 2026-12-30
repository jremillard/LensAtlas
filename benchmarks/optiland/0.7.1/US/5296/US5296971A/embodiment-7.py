"""Endoscope objective, 4 elements, 1 mm, f/3.837. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 0.3262, 1.883),  # 1
    (0.6693, 0.4464, None),
    (1.9291, 1.3759, 1.64),
    (-1.2433, 0.0858, None),
    (INF, 0.3433, 1.52287),  # 5
    (INF, 0.0258, None),
    (INF, 0.5298, 1.52),
    (INF, 0.0854, None),
    (2.0799, 0.897, 1.6968),
    (-0.8862, 0.2259, 1.84666),  # 10
    (-5.2775, 0.0858, None),
    (INF, 0.3433, 1.52287),
    (INF, 0.5429, None),
    (INF, 0.8584, 1.51633),
    (INF, -0.08991649, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5296971A/embodiment-7")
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
