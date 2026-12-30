"""Photographic lens, 5 elements, 4.58 mm, f/2.55. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5461  # um
STOP = 5
EPD = 0.23  # no value depends on it

ROWS = [  # radius, thickness, index
    (-31.207, 0.7, 1.71615),  # 1
    (3.5, 0.4, None),
    (12.0, 2.1, 1.83962),
    (-5.538, 1.2, None),
    (INF, 1.7, None),  # 5
    (-30.274, 1.8, 1.83962),
    (-5.107, 0.1, None),
    (7.501, 1.0, 1.85504),
    (3.5, 0.3, None),
    (7.902, 2.3, 1.77621),  # 10
    (-16.162, 1.5, None),
    (INF, 1.9, 1.51825),
    (INF, 0.4052891, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6075658A/embodiment-3")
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
