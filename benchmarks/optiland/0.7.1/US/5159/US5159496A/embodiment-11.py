"""Lithography lens, two times smaller, 100 mm. Optiland 0.7.1.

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
    (53.6, 1.9, 1.54221),  # 1
    (32.3, 7.8, 1.57899),
    (116.0, 0.1, None),
    (55.6, 4.7, 1.57899),
    (106.0, 0.1, None),  # 5
    (36.0, 9.5, 1.57899),
    (720.0, 3.7, 1.54221),
    (20.4, 24.0, None),
    (-23.8, 3.3, 1.56508),
    (-86.0, 13.0, 1.57899),  # 10
    (-18.4, 2.8, 1.54221),
    (-43.8, 0.1, None),
    (-260.0, 4.6, 1.57899),
    (-58.3, 0.1, None),
    (-261.0, 3.7, 1.57899),  # 15
    (-86.6, 99.1935, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5159496A/embodiment-11")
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
