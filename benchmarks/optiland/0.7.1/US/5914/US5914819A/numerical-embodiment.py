"""Copying lens, 8 elements, 195.4 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (-63.49, 1.36, 1.60729),  # 1
    (207.09, 0.59, None),
    (37.03, 3.93, 1.8061),
    (280.15, 0.36, None),
    (-753.65, 2.29, 1.834),  # 5
    (39.45, 1.43, None),
    (281.36, 2.49, 1.7725),
    (-52.92, 2.77, None),
    (INF, 2.77, None),
    (52.92, 2.49, 1.7725),  # 10
    (-281.36, 1.43, None),
    (-39.45, 2.29, 1.834),
    (753.65, 0.36, None),
    (-280.15, 3.93, 1.8061),
    (-37.03, 0.59, None),  # 15
    (-207.09, 1.36, 1.60729),
    (63.49, 380.0736, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5914819A/numerical-embodiment")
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
