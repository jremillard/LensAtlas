"""Camera lens, 7 elements, 1 mm, f/1.25. Optiland 0.7.1.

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
    (6.435, 0.23, 1.7725),  # 1
    (2.032, 0.47, None),
    (7.799, 0.67, 1.80517),
    (-5.342, 0.03, None),
    (1.413, 0.16, 1.7725),  # 5
    (0.85, 0.87, None),
    (INF, 0.5, None),
    (-1.875, 0.86, 1.71299),
    (-1.598, 0.3, None),
    (INF, 0.7, None),  # 10
    (-38.308, 0.2, 1.80517),
    (1.621, 0.9, 1.71299),
    (-3.191, 0.03, None),
    (2.248, 0.59, 1.7725),
    (51.783, 0.0, None),  # 15
    (INF, 0.78, 1.51632),
    (INF, 1.27, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6549344B2/table-4")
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
