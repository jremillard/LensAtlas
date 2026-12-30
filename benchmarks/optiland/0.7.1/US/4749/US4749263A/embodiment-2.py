"""Telephoto lens with rear converter, 7 elements, 87.5 mm, f/7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (12.751, 3.826, 1.7885),  # 1
    (34.311, 0.9, None),
    (-58.87, 2.247, 1.6727),
    (11.206, 1.078, None),
    (56.3, 1.061, 1.65446),  # 5
    (10.264, 4.162, 1.805),
    (-28.811, 1.2, None),
    (INF, 1.2, None),
    (240.884, 0.773, 1.834),
    (13.598, 0.998, None),  # 10
    (11.711, 2.926, 1.62588),
    (-14.604, 1.525, None),
    (-11.375, 0.774, 1.85),
    (-754.775, 51.39025, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4749263A/embodiment-2")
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
