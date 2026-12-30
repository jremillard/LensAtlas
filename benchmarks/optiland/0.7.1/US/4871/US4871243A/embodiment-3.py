"""Camera lens, 10 elements, 51 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (267.298, 3.0, 1.6968),  # 1
    (-97.829, 0.15, None),
    (23.889, 2.6, 1.8061),
    (63.962, 0.7, None),
    (476.071, 3.45, 1.70154),  # 5
    (18.344, 0.72, None),
    (26.132, 2.9, 1.72),
    (28.25, 3.5, None),
    (INF, 5.27, None),
    (-14.22, 1.47, 1.80518),  # 10
    (-1460.734, 3.6, 1.834),
    (-18.988, 0.15, None),
    (471.796, 3.18, 1.804),
    (-34.315, 0.8, None),
    (52.985, 1.63, 1.7859),  # 15
    (243.3, 1.15, 1.65844),
    (33.32, 2.5, None),
    (112.9, 1.44, 1.51633),
    (396.556, 38.42217, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4871243A/embodiment-3")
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
