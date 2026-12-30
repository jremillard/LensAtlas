"""Laser recording system with collimator, relay lenses and objective, 780 nm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.78  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 4.861  # of the object

ROWS = [  # radius, thickness, index
    (-7.871, 1.9, 1.86888),  # 1
    (-6.23, 1.97, None),
    (16.83, 1.9, 1.61139),
    (-7.241, 1.2, 1.82484),
    (-15.563, 6.28, None),  # 5
    (36.25, 1.3, 1.82484),
    (14.372, 0.45, None),
    (116.842, 1.6, 1.72007),
    (-17.35, 4.0, None),
    (INF, 6.0, 1.51072),  # 10
    (INF, 5.028, None),
    (34.0, 2.0, 1.68468),
    (-24.5, 1.5, 1.78565),
    (-180.77, 94.841, None),
    (180.77, 1.5, 1.78565),  # 15
    (24.5, 2.0, 1.68468),
    (-34.0, 38.075, None),
    (INF, 56.0, 1.51072),
    (INF, 10.0, None),
    (7.056, 1.17, 1.76203),  # 20
    (-80.922, 0.43, None),
    (-6.667, 0.8, 1.82484),
    (4.194, 1.42, 1.76203),
    (-65.76, 0.78, None),
    (16.72, 1.22, 1.76203),  # 25
    (-8.327, 0.05, None),
    (3.3, 1.15, 1.76203),
    (6.818, 1.783, None),
    (INF, 1.2, 1.51072),
    (INF, -0.0004239233, None),  # 30
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5471456A/embodiment-1")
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
out["m"] = abs(magnification(lens))
print(json.dumps(out))
