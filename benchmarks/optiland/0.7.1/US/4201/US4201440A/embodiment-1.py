"""Micro film lens for 365 nm, 1/10, NA 0.30, embodiment 1. Optiland 0.7.1.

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
    (-1.6918, 0.3359, 1.50405),  # 1
    (-2.5058, 0.1679, 1.67357),
    (7.4793, 1.3684, None),
    (34.4297, 0.2749, 1.64083),
    (-2.9883, 0.0084, None),  # 5
    (2.5689, 0.3594, 1.64083),
    (-13.5736, 0.0041, None),
    (1.2594, 0.2603, 1.64083),
    (2.4748, 0.0041, None),
    (0.9243, 0.2314, 1.64083),  # 10
    (1.1089, 0.0041, None),
    (0.7576, 0.2939, 1.58016),
    (4.9475, 0.1259, 1.67357),
    (0.3169, 0.3421, None),
    (-0.8299, 0.1446, 1.67357),  # 15
    (-2.0211, 0.033, None),
    (-2.4178, 0.0715, 1.5493),
    (0.43, 0.1572, 1.66596),
    (-0.8009, 0.0278, None),
    (0.4379, 0.2079, 1.50405),  # 20
    (0.8048, 0.06503975, None),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4201440A/embodiment-1")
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
