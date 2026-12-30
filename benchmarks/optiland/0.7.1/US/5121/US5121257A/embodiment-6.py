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
    (35.626, 17.52, 1.83945),  # 1
    (122.127, 2.94, 1.65803),
    (26.029, 1.48, None),
    (38.069, 1.92, 1.61673),
    (16.185, 7.03, 1.49845),  # 5
    (82.314, 8.23, None),
    (-74.796, 4.56, 1.49845),
    (-26.797, 1.0, None),
    (-21.034, 3.06, 1.72538),
    (1109.665, 17.88, 1.88814),  # 10
    (-35.408, 87.81, None),
    (INF, 1.0, 1.51825),
    (INF, -0.01763116, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5121257A/embodiment-6")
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
