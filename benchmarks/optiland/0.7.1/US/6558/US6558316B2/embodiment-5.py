"""Endoscope objective, 4 elements, 1.16211 mm, f/12.523. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.058  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 0.34, 1.9),  # 1
    (0.874, 0.33, None),
    (INF, 0.31, 1.514),
    (INF, 0.09, None),
    (1.392, 0.68, 1.84666),  # 5
    (INF, 0.03, None),
    (INF, 0.31, 1.514),
    (INF, 0.03, None),
    (INF, 0.45, 1.72916),
    (-2.942, 0.12, None),  # 10
    (INF, 0.65, 1.51633),
    (-1.581, 0.45, None),
    (INF, 1.15, 1.51633),
    (INF, 0.01, 1.51),
    (INF, 0.8, 1.52),  # 15
    (INF, 0.01, 1.56),
    (INF, 0.0, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6558316B2/embodiment-5")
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
