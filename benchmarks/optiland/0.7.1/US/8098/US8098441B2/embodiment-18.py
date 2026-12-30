"""Endoscope objective, 5 elements, 1 mm, f/7.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (6.2316, 0.2383, 1.88815),  # 1
    (0.7298, 0.4493, None),
    (5.8354, 1.0961, 1.93429),
    (INF, 0.0204, None),
    (INF, 1.7021, 1.83945),  # 5
    (-1.5523, 0.0681, None),
    (2.3645, 1.2936, 1.48915),
    (-1.4515, 0.2451, 1.93429),
    (-4.6058, 0.0681, None),
    (INF, 0.2111, 1.51563),  # 10
    (INF, 0.4582, None),
    (INF, 0.2723, 1.52498),
    (INF, 0.0204, None),
    (INF, 0.6808, 1.51825),
    (INF, 0.4425, 1.50792),  # 15
    (INF, 0.0, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8098441B2/embodiment-18")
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
