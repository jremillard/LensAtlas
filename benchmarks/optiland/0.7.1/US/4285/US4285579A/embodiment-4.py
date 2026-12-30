"""Symmetric copying lens with four lenses, F/5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.05  # no value depends on it
DISTANCE = 1.9035  # of the object

ROWS = [  # radius, thickness, index
    (0.29039, 0.0544, 1.6485),  # 1
    (-0.76262, 0.0233, None),
    (-0.4031, 0.0051, 1.58144),
    (0.41535, 0.01885, None),
    (INF, 0.01885, None),  # 5
    (-0.41535, 0.0051, 1.58144),
    (0.4031, 0.0233, None),
    (0.76262, 0.0544, 1.6485),
    (-0.29039, 1.903563, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4285579A/embodiment-4")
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
out["lens_1"] = None  # this program cannot calculate it
out["lens_2"] = None  # this program cannot calculate it
print(json.dumps(out))
