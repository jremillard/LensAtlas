"""Reproduction lens, 7 elements, 100 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (98.32, 22.17, 1.6935),  # 1
    (555.26, 0.13, None),
    (46.067, 21.33, 1.6935),
    (643.3, 4.17, 1.62364),
    (26.048, 32.45, None),  # 5
    (-28.681, 5.83, 1.69895),
    (127.04, 15.92, 1.6935),
    (-47.433, 0.2, None),
    (-449.49, 9.17, 1.6935),
    (-65.928, 0.17, None),  # 10
    (144.747, 9.17, 1.6935),
    (-285.68, 26.35, None),
    (INF, 38.67, 1.51633),
    (INF, 7.82732, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4517589A/table-10")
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
