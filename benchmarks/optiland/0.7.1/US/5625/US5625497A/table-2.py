"""Camera lens, 7 elements, 5.31 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.27  # no value depends on it

ROWS = [  # radius, thickness, index
    (9.954, 1.0, 1.804),  # 1
    (3.89, 1.32, None),
    (52.299, 2.47, 1.51742),
    (-18.963, 0.88, None),
    (7.505, 2.42, 1.7725),  # 5
    (-9.7, 0.7, None),
    (INF, 1.66, None),
    (-4.732, 0.7, 1.84666),
    (6.704, 0.17, None),
    (18.734, 2.27, 1.7725),  # 10
    (-4.847, 0.1, None),
    (9.428, 3.04, 1.7725),
    (-24.851, 2.56, None),
    (INF, 1.29, 1.51633),
    (INF, -0.0009820801, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5625497A/table-2")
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
