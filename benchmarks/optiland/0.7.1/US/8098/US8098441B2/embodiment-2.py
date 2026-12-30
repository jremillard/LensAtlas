"""Endoscope objective, 5 elements, 1 mm, f/4.88. Optiland 0.7.1.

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
    (8.2528, 0.4798, 1.88815),  # 1
    (0.8636, 0.943, None),
    (11.6095, 0.9842, 1.81078),
    (INF, 0.0343, None),
    (INF, 1.6667, 1.81078),  # 5
    (-1.8605, 0.123, None),
    (4.3282, 1.2672, 1.73234),
    (-1.4322, 0.3814, 1.93429),
    (-6.5205, 0.1722, None),
    (INF, 0.3814, 1.51965),  # 10
    (INF, 0.5905, None),
    (INF, 1.6874, 1.51825),
    (INF, 0.0, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8098441B2/embodiment-2")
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
