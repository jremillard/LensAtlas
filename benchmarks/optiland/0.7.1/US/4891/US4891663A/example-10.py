"""Lithography lens for 248 nm, 1:10, NA 0.35. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 628.0156  # of the object

ROWS = [  # radius, thickness, index
    (422.756, 8.0, 1.52113),  # 1
    (150.109, 6.85, None),
    (1880.246, 8.0, 1.52113),
    (191.73, 20.0, None),
    (201.773, 24.0, 1.52113),  # 5
    (-198.369, 1.0, None),
    (221.404, 20.0, 1.52113),
    (14386.6, 85.0, None),
    (62.746, 20.0, 1.52113),
    (43.854, 55.0, None),  # 10
    (-123.923, 12.0, 1.52113),
    (90.04, 30.0, None),
    (-36.999, 20.0, 1.52113),
    (-49.482, 27.5, None),
    (-519.716, 18.0, 1.52113),  # 15
    (-110.023, 1.0, None),
    (311.39, 16.5, 1.52113),
    (-265.186, 1.0, None),
    (121.675, 18.5, 1.52113),
    (746.328, 1.0, None),  # 20
    (68.124, 20.0, 1.52113),
    (122.498, 72.06527, None),  # 22
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4891663A/example-10")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
print(json.dumps(out))
