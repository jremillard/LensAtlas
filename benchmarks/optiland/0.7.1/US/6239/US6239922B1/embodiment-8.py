"""Endoscope objective, 2 elements, 1.98 mm, f/4.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.099  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 1.0, 1.883),  # 1
    (INF, 1.0, 1.883),
    (INF, 0.05, None),
    (1.5896, 1.2382, 1.883),
    (1.3113, 0.0492, None),  # 5
    (INF, 0.03, None),
    (INF, 0.35, 1.51633),
    (INF, 0.05, None),
    (INF, 0.35, 1.51633),
    (INF, 0.03, None),  # 10
    (INF, 0.3974, 1.883),
    (-1.2362, 0.4069, None),
    (INF, 1.0, 1.494),
    (INF, 0.4, 1.51633),
    (INF, 0.0, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6239922B1/embodiment-8")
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
