"""Endoscope objective, 5 elements, 1 mm, f/12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 0.1301, 1.883),  # 1
    (0.5568, 0.6251, None),
    (9.0785, 0.7785, 1.60342),
    (-1.0737, 0.1162, None),
    (INF, 0.746, 1.51633),  # 5
    (INF, 0.1162, None),
    (1.4999, 0.5461, 1.51633),
    (-0.9017, 0.2324, None),
    (-0.6921, 0.1487, 1.84666),
    (INF, 0.1859, 1.883),  # 10
    (-1.7704, 0.1162, None),
    (INF, 0.8134, 1.54869),
    (INF, 1.7936, 1.68893),
    (INF, 0.0005, None),
    (INF, 0.2515, 1.68893),  # 15
    (INF, 0.0004, None),
    (INF, 0.1162, 1.51633),
    (INF, -0.1851629, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4986642A/embodiment-5")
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
