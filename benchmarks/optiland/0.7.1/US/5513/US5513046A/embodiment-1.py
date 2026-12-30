"""Photographic lens, 6 elements, 8.24 mm, f/1.24. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7  # not given in the patent
EPD = 0.41  # no value depends on it

ROWS = [  # radius, thickness, index
    (20.378, 2.85, 1.755),  # 1
    (5594.112, 0.18, None),
    (13.877, 1.71, 1.49),
    (5.021, 5.03, None),
    (-6.338, 6.22, 1.713),  # 5
    (-10.12, 6.58, None),
    (80.292, 2.5, 1.80518),
    (9.806, 4.81, 1.71298),
    (-16.935, 0.15, None),
    (12.271, 3.5, 1.713),  # 10
    (67.431, 1.0, None),
    (INF, 4.0, 1.5168),
    (INF, 6.917932, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5513046A/embodiment-1")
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
