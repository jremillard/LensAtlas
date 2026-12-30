"""Endoscope objective, 7 elements, 1 mm, f/6.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 0.0961, 1.883),  # 1
    (0.5274, 0.3228, None),
    (-19.289, 0.2947, 1.883),
    (-68.9735, 0.0258, None),
    (1.2365, 0.25, 1.64769),  # 5
    (8.793, 0.3015, None),
    (2.3531, 0.3077, 1.51633),
    (-0.9412, 0.1154, 1.84666),
    (-1.1878, 0.0192, None),
    (2.7473, 0.2966, 1.51633),  # 10
    (-1.1497, 0.2049, None),
    (-0.6852, 0.2324, 1.8833),
    (-1.1725, 0.1291, None),
    (INF, 2.8846, 1.51633),
    (INF, -0.172824, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4986642A/embodiment-12")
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
