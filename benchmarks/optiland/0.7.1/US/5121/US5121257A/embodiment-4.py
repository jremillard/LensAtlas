"""Reproduction lens, 7 elements, 100 mm, f/4. Optiland 0.7.1.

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
    (34.164, 16.28, 1.83945),  # 1
    (96.506, 3.03, 1.65803),
    (25.794, 1.46, None),
    (40.027, 1.92, 1.61673),
    (16.069, 6.3, 1.49845),  # 5
    (93.487, 9.29, None),
    (-70.292, 4.14, 1.49845),
    (-26.061, 1.0, None),
    (-20.242, 3.49, 1.72538),
    (-587.561, 16.6, 1.88814),  # 10
    (-34.164, 88.43, None),
    (INF, 1.0, 1.51825),
    (INF, -0.01473035, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5121257A/embodiment-4")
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
