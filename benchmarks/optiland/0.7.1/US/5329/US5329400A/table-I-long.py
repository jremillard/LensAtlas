"""Lens with exchangeable front groups for a still video camera, long focal length. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.7  # no value depends on it

ROWS = [  # radius, thickness, index
    (6.8, 2.0, 1.7995),  # 1
    (117.519, 1.04, None),
    (19.914, 0.9, 1.68893),
    (5.341, 0.8, None),
    (-5.501, 0.9, 1.68893),  # 5
    (4.17, 1.2, None),
    (10.707, 2.23, 1.713),
    (-5.166, 12.63, None),
    (15.55, 1.6, 1.62041),
    (INF, 0.1, None),  # 10
    (15.55, 1.6, 1.62041),
    (INF, 0.0, None),
    (INF, 5.0, 1.51633),
    (INF, -0.0683406, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5329400A/table-I-long")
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
