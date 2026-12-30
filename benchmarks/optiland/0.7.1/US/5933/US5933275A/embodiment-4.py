"""Relay lens system for an endoscope, 1:1, numerical aperture 0.097. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 18
EPD = 1.0  # no value depends on it
DISTANCE = 4.0  # of the object

ROWS = [  # radius, thickness, index
    (18.929, 43.7, 1.62004),  # 1
    (INF, 2.657, None),
    (30.2291, 3.0, 1.883),
    (-30.2291, 2.657, None),
    (INF, 43.7, 1.62004),  # 5
    (-18.929, 4.0, None),
    (INF, 4.0, None),
    (18.929, 43.7, 1.62004),
    (INF, 2.657, None),
    (30.2291, 3.0, 1.883),  # 10
    (-30.2291, 2.657, None),
    (INF, 43.7, 1.62004),
    (-18.929, 4.0, None),
    (INF, 4.0, None),
    (18.929, 43.7, 1.62004),  # 15
    (INF, 2.0, 1.56384),
    (-6.356, 1.0, 1.76182),
    (-12.8029, 3.2357, None),
    (12.8029, 1.0, 1.76182),
    (6.356, 2.0, 1.56384),  # 20
    (INF, 43.7, 1.62004),
    (-18.929, 4.0, None),  # 22
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5933275A/embodiment-4")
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
