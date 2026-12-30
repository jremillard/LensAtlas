"""Copying lens 1:1, 10 elements, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.4  # no value depends on it
DISTANCE = 0.0  # of the object

ROWS = [  # radius, thickness, index
    (INF, 0.3, 1.5168),  # 1
    (INF, 9.74, None),
    (5.6335, 1.195, 1.6516),
    (-42.35, 0.05, None),
    (3.485, 1.175, 1.6516),  # 5
    (22.772, 0.25, 1.6134),
    (2.0797, 0.12, None),
    (3.1449, 1.057, 1.62041),
    (-3.326, 0.25, 1.6134),
    (3.0877, 0.0945, None),  # 10
    (INF, 0.0945, None),
    (-3.0877, 0.25, 1.6134),
    (3.326, 1.057, 1.62041),
    (-3.1449, 0.12, None),
    (-2.0797, 0.25, 1.6134),  # 15
    (-22.772, 1.175, 1.6516),
    (-3.48, 0.05, None),
    (42.35, 1.195, 1.6516),
    (-5.6335, 10.00955, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4319809A/table-i")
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
