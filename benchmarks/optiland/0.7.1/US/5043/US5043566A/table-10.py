"""Laser scanning lens, 6 elements, 151.207 mm, f/6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.86  # um
STOP = 1
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (-63.45, 14.0, 1.80593),  # 1
    (-155.86, 6.83, None),
    (-155.0, 24.75, 1.80593),
    (-96.016, 1.54, None),
    (-487.37, 21.7, 1.80593),  # 5
    (-192.98, 1.5, None),
    (684.351, 20.2, 1.80593),
    (-684.351, 1.5, None),
    (200.0, 22.0, 1.80593),
    (312.4, 24.4, None),  # 10
    (173.534, 30.0, 1.80593),
    (126.66, 24.0, None),
    (INF, 28.0, 1.79807),
    (INF, 86.357246, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5043566A/table-10")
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
