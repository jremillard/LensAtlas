"""Reproduction lens, 9 elements, 50.17 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (23.0, 4.14, 1.80642),  # 1
    (65.589, 0.18, None),
    (14.9, 4.2, 1.62287),
    (62.439, 1.5, 1.74618),
    (10.539, 5.73, None),  # 5
    (INF, 2.0, 1.81264),
    (-12.0, 0.8, 1.81265),
    (12.0, 2.0, 1.81264),
    (INF, 7.27, None),
    (-12.074, 1.5, 1.67158),  # 10
    (-41.418, 3.8, 1.74679),
    (-17.0, 0.1, None),
    (-260.0, 4.66, 1.72341),
    (-29.839, 33.46361, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5568325A/table-5")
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
