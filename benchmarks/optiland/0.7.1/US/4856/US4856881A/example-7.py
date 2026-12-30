"""Camera lens, 8 elements, 13.1 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.65  # no value depends on it

ROWS = [  # radius, thickness, index
    (56.01, 3.5, 1.80518),  # 1
    (-6382.79, 0.15, None),
    (28.83, 1.9, 1.6968),
    (11.09, 25.34, None),
    (-25.17, 1.9, 1.53172),  # 5
    (20.81, 3.5, 1.804),
    (67.17, 7.2, None),
    (INF, 1.2, None),
    (-477.86, 3.8, 1.6968),
    (-26.74, 0.15, None),  # 10
    (44.04, 6.0, 1.60311),
    (-19.06, 2.5, 1.84666),
    (-62.8, 0.15, None),
    (30.31, 3.6, 1.713),
    (588.56, 14.0, None),  # 15
    (INF, 5.4, 1.51633),
    (INF, 6.123468, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4856881A/example-7")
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
