"""Laser scanning lens, 6 elements, 151.05 mm, f/5.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.488  # um
STOP = 1
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (-64.955, 13.535, 1.80593),  # 1
    (-127.339, 11.967, None),
    (-133.744, 22.572, 1.80593),
    (-98.352, 1.5, None),
    (-411.049, 19.553, 1.80593),  # 5
    (-193.39, 1.5, None),
    (884.898, 19.089, 1.80593),
    (-647.956, 1.5, None),
    (220.514, 35.0, 1.80593),
    (417.11, 6.899, None),  # 10
    (170.175, 40.0, 1.80593),
    (121.495, 125.817856, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5055663A/example-1")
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
