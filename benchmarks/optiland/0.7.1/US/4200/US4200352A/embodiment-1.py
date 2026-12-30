"""Reproduction lens, 10 elements, 1 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.365  # um
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (1.6944, 0.2531, 1.65306),  # 1
    (-7.995, 0.0027, None),
    (0.9213, 0.2268, 1.75176),
    (1.5006, 0.0757, None),
    (12.8265, 0.1209, 1.52619),  # 5
    (0.4699, 0.2956, None),
    (-0.4592, 0.0947, 1.80878),
    (4.9587, 0.3022, 1.65306),
    (-0.7641, 0.0039, None),
    (2.6951, 0.0757, 1.69992),  # 10
    (0.9254, 0.3022, 1.65306),
    (-1.2079, 0.0037, None),
    (1.8887, 0.1588, 1.65306),
    (-299.8532, 0.0259, None),
    (0.9668, 0.189, 1.75376),  # 15
    (0.5543, 0.432, 1.65306),
    (1.3012, 0.317679, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4200352A/embodiment-1")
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
