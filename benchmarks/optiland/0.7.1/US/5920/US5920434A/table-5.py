"""Reproduction lens, 6 elements, 60.03 mm. Optiland 0.7.1.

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
    (18.806, 4.0, 1.57135),  # 1
    (113.58, 0.3, None),
    (19.671, 4.91, 1.56907),
    (-48.07, 1.5, 1.6134),
    (11.634, 9.2, None),  # 5
    (-12.146, 1.5, 1.6134),
    (30.011, 4.86, 1.56907),
    (-21.477, 1.57, None),
    (INF, 3.8, 1.6393),
    (-26.328, 37.590926, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5920434A/table-5")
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
