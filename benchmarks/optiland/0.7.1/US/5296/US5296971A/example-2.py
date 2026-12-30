"""Endoscope objective, 4 elements, 1 mm, f/6.55. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 0.3557, 1.8833),  # 1
    (0.7148, 0.8892, None),
    (1.675, 0.7592, 1.68893),
    (-1.675, 0.0611, None),
    (INF, 0.2371, 1.52287),  # 5
    (INF, 0.0178, None),
    (INF, 0.3675, 1.52),
    (INF, 0.0178, None),
    (INF, 0.5928, 1.6968),
    (-0.5928, 0.2371, 1.84666),  # 10
    (-1.6857, 0.0593, None),
    (INF, 0.2371, 1.52287),
    (INF, 0.8628, None),
    (INF, 1.2448, 1.51633),
    (INF, -0.118801, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5296971A/example-2")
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
