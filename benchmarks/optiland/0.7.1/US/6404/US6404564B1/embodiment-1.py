"""Projection lens, 6 elements, 24.54 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (34.4995, 2.1, 1.67003),  # 1
    (23.8795, 2.83725, None),
    (56.07, 2.0, 1.62374),
    (17.9307, 21.18967, None),
    (20.5185, 7.31151, 1.58144),  # 5
    (-57.2746, 1.57519, None),
    (21.9231, 2.94241, 1.8042),
    (46.8435, 1.70428, None),
    (-31.0208, 4.99974, 1.80518),
    (17.1555, 0.68743, None),  # 10
    (41.0194, 4.15757, 1.8042),
    (-23.2391, 30.008924, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6404564B1/embodiment-1")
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
