"""Camera lens, 6 elements, 2.1 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.1  # no value depends on it

ROWS = [  # radius, thickness, index
    (7.73, 2.22, 2.082),  # 1
    (3.4, 2.21, None),
    (-10000.0, 0.8, 1.7725),
    (2.73, 1.02, None),
    (14.54, 2.49, 1.7999),  # 5
    (-8.8, 1.6, None),
    (INF, 0.24, None),
    (23.31, 2.86, 1.8348),
    (-5.97, 0.17, None),
    (9.29, 2.81, 1.755),  # 10
    (-3.17, 1.18, 2.1435),
    (-9.39, 2.96, None),
    (INF, 0.4, 1.5168),
    (INF, 0.25, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7580205B2/example-7")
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
