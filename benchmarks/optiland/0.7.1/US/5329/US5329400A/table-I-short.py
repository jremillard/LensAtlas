"""Lens with exchangeable front groups for a still video camera, short focal length. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.37  # no value depends on it

ROWS = [  # radius, thickness, index
    (-2.938, 2.0, 1.7725),  # 1
    (-3.276, 0.1, None),
    (7.123, 1.25, 1.7725),
    (-10.785, 0.45, None),
    (-4.359, 1.5, 1.84666),  # 5
    (234.195, 1.05, None),
    (-4.141, 1.25, 1.7725),
    (-3.926, 3.56, None),
    (15.55, 1.6, 1.62041),
    (INF, 0.1, None),  # 10
    (15.55, 1.6, 1.62041),
    (INF, 0.0, None),
    (INF, 5.0, 1.51633),
    (INF, -0.02546298, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5329400A/table-I-short")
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
