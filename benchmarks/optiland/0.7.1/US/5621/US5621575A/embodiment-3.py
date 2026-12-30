"""Camera lens, 7 elements, 100 mm, f/4.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (45.895, 3.92, 1.49804),  # 1
    (29.337, 12.98, None),
    (47.708, 18.99, 1.60135),
    (-31.249, 7.63, 1.60101),
    (63.013, 9.8, None),  # 5
    (107.167, 21.79, 1.805),
    (-33.105, 2.32, 1.64288),
    (103.925, 2.24, None),
    (889.052, 8.44, 1.80069),
    (-53.996, 9.83, None),  # 10
    (-34.361, 3.92, 1.52),
    (-150.683, 61.89, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5621575A/embodiment-3")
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
