"""Endoscope objective, 5 elements, 1 mm, f/5.6. Optiland 0.7.1.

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
    (5.365, 0.483, 1.883),  # 1
    (0.822, 0.815, None),
    (INF, 0.719, 1.92286),
    (-6.331, 0.172, None),
    (INF, 0.086, None),  # 5
    (-4.964, 0.858, 1.7725),
    (-1.49, 0.558, None),
    (4.178, 0.322, 1.92286),
    (1.449, 1.395, 1.6968),
    (-2.948, 0.797, None),  # 10
    (INF, 1.073, 1.51633),
    (INF, 0.322, 1.51),
    (INF, -0.037434, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9140888B2/example-5")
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
