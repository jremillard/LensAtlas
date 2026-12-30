"""Fast compact camera lens of moderate wide angle, F/2, the rear group moves for focusing. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (0.5564, 0.09565, 1.8061),  # 1
    (1.40537, 0.00241, None),
    (0.30764, 0.09779, 1.65844),
    (0.72123, 0.00376, None),
    (0.78664, 0.0241, 1.76182),  # 5
    (0.22933, 0.24161, None),
    (-0.33772, 0.04034, 1.68893),
    (-0.42778, 0.00241, None),
    (-3.18394, 0.0241, 1.56732),
    (0.831, 0.11878, 1.7432),  # 10
    (-0.65939, 0.5410168, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4784480A/example-3")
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
