"""Endoscope objective, 6 elements, 1 mm, f/2. Optiland 0.7.1.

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
    (3.7225, 0.432, 1.58913),  # 1
    (0.5756, 0.432, None),
    (INF, 0.5076, None),
    (INF, 0.0648, None),
    (-3.1771, 0.8531, 1.6968),  # 5
    (-1.3413, 0.0972, None),
    (11.6436, 0.7991, 1.6968),
    (-3.216, 0.0972, None),
    (3.1382, 1.5011, 1.618),
    (-1.689, 0.378, 1.84666),  # 10
    (4.4406, 0.2592, None),
    (1.7397, 1.3391, 1.51633),
    (INF, -0.00216226, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4902115A/embodiment-1")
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
