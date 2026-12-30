"""Camera lens, 5 elements, 8.6 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.43  # no value depends on it

ROWS = [  # radius, thickness, index
    (5.79, 1.21, 1.5168),  # 1
    (3.83, 1.9, None),
    (10.82, 0.82, 1.755),
    (16.66, 2.39, None),
    (INF, 0.72, None),  # 5
    (-5.99, 3.5, 1.834),
    (-6.15, 1.0, None),
    (11.51, 3.91, 1.7725),
    (-5.6, 1.5, 1.8467),
    (-44.1, 8.28, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7746572B2/example-4")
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
