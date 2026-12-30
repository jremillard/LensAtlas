"""Camera lens, 7 elements, 1 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (4.01, 0.24, 1.7725),  # 1
    (2.053, 0.49, None),
    (3.413, 0.7, 1.80517),
    (-31.731, 0.03, None),
    (2.289, 0.16, 1.7725),  # 5
    (0.891, 0.91, None),
    (INF, 0.52, None),
    (-2.478, 0.89, 1.71299),
    (-1.882, 0.31, None),
    (INF, 0.72, None),  # 10
    (47.662, 0.21, 1.80517),
    (1.633, 0.94, 1.71299),
    (-3.235, 0.03, None),
    (2.518, 0.62, 1.7725),
    (-101.693, 0.0, None),  # 15
    (INF, 0.81, 1.51632),
    (INF, 1.32, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6549344B2/example-1")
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
