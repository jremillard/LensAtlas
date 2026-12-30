"""Telephoto lens, 9 elements, 292.09 mm, f/5.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (78.443, 8.95, 1.70154),  # 1
    (196.376, 11.23, None),
    (162.421, 2.9, 1.8061),
    (48.89, 0.4, None),
    (48.983, 15.23, 1.497),  # 5
    (-980.69, 0.2, None),
    (83.853, 22.88, 1.62041),
    (198.667, 5.55, None),
    (3014.02, 4.2, 1.80518),
    (-89.782, 2.8, 1.744),  # 10
    (76.243, 32.87, None),
    (INF, 38.15, None),
    (279.18, 3.0, 1.7432),
    (62.493, 19.14, None),
    (82.985, 2.1, 1.80518),  # 15
    (40.408, 9.85, 1.8061),
    (701.151, 81.201034, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7239455B2/example-2")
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
