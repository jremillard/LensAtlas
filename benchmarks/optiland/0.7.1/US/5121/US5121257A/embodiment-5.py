"""Reproduction lens, 7 elements, 100 mm, f/3.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 6
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (35.333, 17.88, 1.83945),  # 1
    (119.23, 2.32, 1.65803),
    (25.415, 1.36, None),
    (35.723, 1.28, 1.61673),
    (16.131, 6.92, 1.49845),  # 5
    (73.265, 8.81, None),
    (-78.477, 4.33, 1.49845),
    (-28.366, 1.04, None),
    (-21.792, 2.57, 1.72538),
    (417.165, 17.88, 1.88814),  # 10
    (-35.89, 87.84, None),
    (INF, 1.0, 1.51825),
    (INF, 0.009882036, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5121257A/embodiment-5")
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
