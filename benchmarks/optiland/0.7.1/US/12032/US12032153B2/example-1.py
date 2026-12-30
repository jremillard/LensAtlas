"""Endoscope objective, 5 elements, 1 mm, f/5.56. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 7
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 0.3186, 1.88815),  # 1
    (1.2075, 1.147, None),
    (INF, 1.2744, 1.523),
    (INF, 0.2549, None),
    (12.8638, 1.5293, 1.88815),  # 5
    (-2.6142, 0.0478, None),
    (INF, 0.0478, None),
    (INF, 1.1948, None),
    (7.559, 1.4815, 1.88815),
    (-1.5309, 0.4779, 1.97189),  # 10
    (-8.0528, 0.5066, None),
    (5.6075, 1.1789, 1.51825),
    (INF, 0.0159, 1.515),
    (INF, 0.7965, 1.6135),
    (INF, 0.0, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12032153B2/example-1")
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
