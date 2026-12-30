"""Endoscope objective, 3 elements, 0.6629 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.033  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 0.19, 1.7692),  # 1
    (0.47, 0.284, None),
    (INF, 0.19, 1.51633),
    (INF, 0.07, None),
    (0.98, 0.7, 1.69895),  # 5
    (-0.98, 0.15, None),
    (INF, 0.75, 1.514),
    (INF, 0.475, None),
    (1.43, 0.78, 1.883),
    (INF, 0.2, 1.61272),  # 10
    (INF, -0.009941004, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6905462B1/example-4")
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
