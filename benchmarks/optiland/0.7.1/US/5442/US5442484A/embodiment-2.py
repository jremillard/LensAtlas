"""Projection television lens with gap for a mirror, 24 mm F/4.5, embodiment 2. Optiland 0.7.1.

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
    (138.07949, 8.9, 1.6998),  # 1
    (1129.63736, 0.1, None),
    (117.39695, 2.01, 1.61686),
    (32.01591, 11.58, None),
    (165.64017, 2.01, 1.64129),  # 5
    (36.43719, 68.93, None),
    (145.52849, 4.1, 1.81264),
    (-115.3088, 48.14, None),
    (-101.53291, 2.57, 1.81264),
    (41.07525, 13.71, 1.73234),  # 10
    (-70.47261, 0.1, None),
    (142.18918, 4.96, 1.6998),
    (-440.96858, 0.1, None),
    (79.84551, 7.84, 1.6998),
    (259.5719, 5.0, None),  # 15
    (INF, 51.0, 1.51872),
    (INF, 10.91653, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5442484A/embodiment-2")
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
