"""Lens for reading pictures, 1.84 times larger, 100 mm, f/2.8, embodiment 2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 1.0  # no value depends on it
DISTANCE = 113.161  # of the object

ROWS = [  # radius, thickness, index
    (83.232, 10.65, 1.8042),  # 1
    (-671.0, 0.71, None),
    (37.658, 12.1, 1.8042),
    (233.02, 2.48, 1.68893),
    (26.75, 12.14, None),  # 5
    (INF, 10.72, None),
    (-29.769, 2.48, 1.80518),
    (177.83, 18.17, 1.56908),
    (-41.022, 0.71, None),
    (864.69, 11.36, 1.80518),  # 10
    (-89.95, 216.0901, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5768021A/table-3")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
print(json.dumps(out))
