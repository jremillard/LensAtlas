"""Projection television lens with gap for a mirror, 24 mm F/4.5, embodiment 6. Optiland 0.7.1.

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
    (133.71183, 12.0, 1.6998),  # 1
    (897.73287, 0.2, None),
    (131.74787, 3.0, 1.61686),
    (33.61126, 11.25, None),
    (121.1311, 3.0, 1.64129),  # 5
    (32.31767, 55.49, None),
    (148.79356, 10.0, 1.81264),
    (-96.99648, 1.0, None),
    (INF, 35.81, None),
    (-73.31168, 3.03, 1.81264),  # 10
    (39.37385, 18.0, 1.73234),
    (-61.2833, 0.2, None),
    (297.62443, 6.07, 1.6998),
    (-170.03076, 0.2, None),
    (87.18402, 7.64, 1.6998),  # 15
    (INF, 5.0, None),
    (INF, 51.0, 1.51872),
    (INF, 10.99914, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5442484A/embodiment-6")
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
