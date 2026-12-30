"""Optical disc lens, 5 elements, 9.1383 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.46  # no value depends on it

ROWS = [  # radius, thickness, index
    (26.4865, 3.478, 1.5148),  # 1
    (-14.7279, 1.8043, None),
    (-11.2958, 1.5, 1.749),
    (-44.0165, 5.2846, None),
    (10.926, 3.8669, 1.4992),  # 5
    (-12.0589, 2.0, 1.798),
    (-21.6825, 3.2154, None),
    (4.6723, 3.9509, 1.7401),
    (6.5338, 1.662773, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4256374A/embodiment-1")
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
