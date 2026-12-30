"""Zoom lens, 14 elements, 12.9 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.64  # no value depends on it

ROWS = [  # radius, thickness, index
    (139.993, 2.0, 1.80518),  # 1
    (52.2, 7.98, 1.62041),
    (-296.968, 0.1, None),
    (47.4, 5.34, 1.713),
    (169.296, 1.97, None),  # 5
    (297.3, 1.2, 1.67),
    (16.9, 4.5, None),
    (-52.445, 1.2, 1.7725),
    (25.815, 1.63, None),
    (27.625, 3.12, 1.84666),  # 10
    (1141.732, 31.75, None),
    (-30.186, 1.2, 1.618),
    (-199.745, 9.02, None),
    (84.817, 4.59, 1.6968),
    (-49.138, 0.1, None),  # 15
    (44.0, 3.3, 1.713),
    (-800.0, 0.1, None),
    (24.75, 2.83, 1.7725),
    (54.61, 3.14, None),
    (-68.0, 1.2, 1.84666),  # 20
    (56.177, 0.9, None),
    (23.205, 7.32, 1.58913),
    (-174.75, 0.14, None),
    (20.698, 1.5, 1.84666),
    (10.71, 9.66, None),  # 25
    (19.31, 2.88, 1.66892),
    (260.0, 13.57642, None),  # 27
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4490017A/example-2")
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
