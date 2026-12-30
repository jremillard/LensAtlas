"""Zoom lens, 6 elements, 36 mm, f/3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (23.03, 3.58, 1.7725),  # 1
    (-101.27, 0.75, None),
    (-33.67, 1.38, 1.62588),
    (22.89, 2.22, None),
    (-27.6, 2.77, 1.81554),  # 5
    (-19.46, 1.77, None),
    (INF, 2.39, None),
    (23.91, 2.05, 1.834),
    (-73.17, 1.08, None),
    (-21.6, 1.39, 1.69895),  # 10
    (28.12, 1.33, None),
    (-26.66, 2.81, 1.7725),
    (-14.46, 27.082395, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4830474A/example-2")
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
