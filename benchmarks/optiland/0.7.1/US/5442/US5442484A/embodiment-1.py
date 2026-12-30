"""Projection television lens with gap for a mirror, 24 mm F/4.5, embodiment 1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 8
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (139.17585, 8.9, 1.6998),  # 1
    (1401.53292, 0.1, None),
    (132.10005, 3.0, 1.61686),
    (32.25716, 10.94, None),
    (164.89057, 3.0, 1.64129),  # 5
    (35.81876, 65.61, None),
    (134.0199, 4.1, 1.81264),
    (-120.99001, 47.31, None),
    (-104.1879, 2.57, 1.81264),
    (40.63287, 13.71, 1.73234),  # 10
    (-70.25245, 0.1, None),
    (172.2825, 4.96, 1.6998),
    (-275.26863, 0.1, None),
    (75.80423, 7.84, 1.6998),
    (219.6043, 5.0, None),  # 15
    (INF, 51.0, 1.51872),
    (INF, 10.91018, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5442484A/embodiment-1")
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
