"""Relay lens for a rigid endoscope, natural size. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 14.6706  # of the object

ROWS = [  # radius, thickness, index
    (58.646, 2.753, 1.6968),  # 1
    (-23.009, 3.287, None),
    (9.164, 6.216, 1.6968),
    (INF, 1.615, 1.71736),
    (3.524, 4.961, None),  # 5
    (-5.899, 1.615, 1.71736),
    (INF, 6.222, 1.6968),
    (-9.851, 0.374, None),
    (21.179, 8.276, 1.6968),
    (-21.179, 0.374, None),  # 10
    (9.851, 6.222, 1.6968),
    (INF, 1.615, 1.71736),
    (5.899, 4.961, None),
    (-3.524, 1.615, 1.71736),
    (INF, 6.216, 1.6968),  # 15
    (-9.164, 3.287, None),
    (23.009, 2.753, 1.6968),
    (-58.646, 14.6706, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4676606A/embodiment-1")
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
out["m"] = magnification(lens)
print(json.dumps(out))
