"""Photographic lens, 5 elements, 4.56 mm, f/2.55. Optiland 0.7.1.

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
    (-9.445, 0.7, 1.57047),  # 1
    (3.5, 0.5, None),
    (11.136, 2.1, 1.83962),
    (-5.375, 1.0, None),
    (INF, 1.7, None),  # 5
    (-50.0, 1.8, 1.59142),
    (-4.5, 0.1, None),
    (11.039, 1.0, 1.85504),
    (3.942, 0.5, None),
    (7.038, 2.3, 1.83962),  # 10
    (-12.92, 1.7, None),
    (INF, 1.9, 1.51825),
    (INF, 0.004270921, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6075658A/embodiment-4")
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
