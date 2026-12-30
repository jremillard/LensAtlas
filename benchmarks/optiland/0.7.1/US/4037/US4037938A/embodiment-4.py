"""Endoscope objective, 4 elements, 1 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5  # not given in the patent
EPD = 0.051  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 0.66, 1.51633),  # 1
    (1.126, 0.46, None),
    (INF, 4.04, 1.8061),
    (INF, 0.6, None),
    (-4.989, 0.77, 1.6968),  # 5
    (-2.125, 0.17, None),
    (2.066, 1.17, 1.62041),
    (-1.6, 0.37, 1.84666),
    (-5.707, 2.028273, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4037938A/embodiment-4")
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
