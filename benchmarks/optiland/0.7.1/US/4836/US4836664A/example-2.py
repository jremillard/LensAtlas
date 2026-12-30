"""Copier lens, 8 elements, 100.003 mm, f/4.5. Optiland 0.7.1.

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
DISTANCE = 184.212  # of the object

ROWS = [  # radius, thickness, index
    (32.89, 6.963, 1.7725),  # 1
    (-156.615, 0.047, None),
    (-147.066, 4.57, 1.6134),
    (20.376, 1.233, None),
    (23.215, 1.398, 1.589),  # 5
    (18.833, 2.953, 1.48749),
    (40.777, 0.985, None),
    (INF, 0.985, None),
    (-40.777, 2.953, 1.48749),
    (-18.833, 1.398, 1.589),  # 10
    (-23.215, 1.233, None),
    (-20.376, 4.57, 1.6134),
    (147.066, 0.047, None),
    (156.615, 6.963, 1.7725),
    (-32.89, 184.21229, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4836664A/example-2")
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
out["m"] = magnification(lens)
print(json.dumps(out))
