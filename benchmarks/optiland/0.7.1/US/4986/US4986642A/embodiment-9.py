"""Endoscope objective, 5 elements, 1 mm, f/7.6. Optiland 0.7.1.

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
    (INF, 0.1149, 1.51633),  # 1
    (0.4898, 0.9699, None),
    (INF, 0.1149, 1.54869),
    (INF, 0.1126, 1.7859),
    (-1.5407, 0.0689, None),  # 5
    (INF, 0.2297, 1.51633),
    (INF, 0.1149, None),
    (1.6505, 0.2527, 1.56384),
    (-0.6492, 0.1122, None),
    (-0.5428, 0.1149, 1.72825),  # 10
    (9.0796, 0.1149, 1.72916),
    (-1.5806, 0.1654, None),
    (INF, 0.6892, 1.54869),
    (INF, 2.0216, 1.68893),
    (INF, 0.1263, 1.51633),  # 15
    (INF, -0.18139, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4986642A/embodiment-9")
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
