"""Endoscope objective, 4 elements, 0.73 mm, f/5.29. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.036  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 0.45, 1.883),  # 1
    (0.832, 0.32, None),
    (INF, 0.7, 1.80518),
    (INF, 0.3, None),
    (INF, 1.0, 1.80518),  # 5
    (INF, 0.0, None),
    (INF, 0.035, None),
    (INF, 0.6, 1.713),
    (-1.709, 0.3, None),
    (INF, 0.81, 1.713),  # 10
    (-0.703, 0.37, 1.92286),
    (-1.382, 0.7191, None),
    (INF, 1.05, 1.5592),
    (INF, 1.15, 1.5592),
    (INF, 0.15, 1.51633),  # 15
    (INF, 0.0382, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9709796B2/example-1")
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
