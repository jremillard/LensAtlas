"""Laser scanning lens, 6 elements, 151.049 mm, f/5.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.488  # um
STOP = 1
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (-65.222, 13.0, 1.89785),  # 1
    (-120.493, 11.454, None),
    (-126.761, 22.148, 1.80593),
    (-97.368, 1.5, None),
    (-353.605, 19.819, 1.80593),  # 5
    (-178.572, 1.5, None),
    (1053.258, 19.613, 1.80593),
    (-533.913, 1.5, None),
    (223.111, 35.0, 1.80593),
    (410.65, 4.834, None),  # 10
    (161.395, 40.0, 1.80593),
    (118.695, 129.914556, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5055663A/example-3")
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
