"""Fast compact camera lens of moderate wide angle, F/2, the rear group moves for focusing. Optiland 0.7.1.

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
    (0.59198, 0.08432, 1.8061),  # 1
    (1.42818, 0.0025, None),
    (0.30726, 0.10557, 1.60311),
    (0.84121, 0.02, 1.68893),
    (0.23147, 0.26411, None),  # 5
    (-0.33443, 0.0225, 1.6727),
    (-5.3933, 0.06925, 1.8061),
    (-0.55177, 0.0025, None),
    (-35.97, 0.09752, 1.7725),
    (-0.63254, 0.5857575, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4784480A/example-1")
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
out["f_a"] = None  # this program cannot calculate it
out["f_b"] = None  # this program cannot calculate it
out["pupil"] = None  # this program cannot calculate it
print(json.dumps(out))
