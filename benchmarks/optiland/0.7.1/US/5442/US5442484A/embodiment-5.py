"""Projection television lens with gap for a mirror, 24 mm F/4.5, embodiment 5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 9
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (134.0, 12.0, 1.6998),  # 1
    (852.4, 0.2, None),
    (130.4, 3.0, 1.61686),
    (33.758, 11.25, None),
    (122.0, 3.0, 1.64129),  # 5
    (32.15, 55.45, None),
    (148.0, 10.0, 1.81264),
    (-96.892, 1.0, None),
    (INF, 35.85, None),
    (-73.9, 3.0, 1.81264),  # 10
    (39.4, 18.0, 1.73234),
    (-62.25, 0.2, None),
    (297.8, 6.05, 1.6998),
    (-165.07, 0.2, None),
    (87.202, 7.6, 1.6998),  # 15
    (INF, 5.0, None),
    (INF, 51.0, 1.51872),
    (INF, 10.95227, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5442484A/embodiment-5")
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
