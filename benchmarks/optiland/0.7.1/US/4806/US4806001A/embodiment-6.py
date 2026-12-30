"""Endoscope objective, 6 elements, 1 mm, f/3.058. Optiland 0.7.1.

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

ROWS = [  # radius, thickness, index
    (6.0196, 0.3762, 1.883),  # 1
    (1.111, 1.5577, None),
    (2.6673, 1.1023, 1.71736),
    (-6.2168, 0.0405, None),
    (INF, 0.1308, None),  # 5
    (5.17, 0.3762, 1.6968),
    (-1745.3945, 0.0967, None),
    (9.8513, 0.7515, 1.6968),
    (-0.7846, 0.301, 1.80518),
    (-1.2594, 0.2851, None),  # 10
    (-1.0047, 0.2591, 1.72825),
    (-1.4804, 1.003, None),
    (INF, 0.3762, 1.51633),
    (INF, -0.1168056, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4806001A/embodiment-6")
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
