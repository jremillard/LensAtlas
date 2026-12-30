"""Lithography lens for 248 nm, 1:10, NA 0.35. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 599.9915  # of the object

ROWS = [  # radius, thickness, index
    (419.004, 8.0, 1.52113),  # 1
    (121.565, 6.85, None),
    (575.567, 8.0, 1.52113),
    (130.691, 60.0, None),
    (243.521, 24.0, 1.52113),  # 5
    (-189.899, 1.0, None),
    (178.626, 20.0, 1.52113),
    (-587.514, 30.0, None),
    (70.167, 20.0, 1.52113),
    (49.06, 55.0, None),  # 10
    (-80.629, 12.0, 1.52113),
    (162.193, 30.0, None),
    (-38.345, 20.0, 1.52113),
    (-53.859, 1.0, None),
    (-486.676, 18.0, 1.52113),  # 15
    (-88.984, 1.0, None),
    (282.794, 16.5, 1.52113),
    (-231.051, 1.0, None),
    (120.605, 18.5, 1.52113),
    (572.79, 1.0, None),  # 20
    (68.11, 20.0, 1.52113),
    (103.072, 64.11736, None),  # 22
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4891663A/example-6")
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
