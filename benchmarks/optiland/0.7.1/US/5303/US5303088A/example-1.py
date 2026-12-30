"""Camera lens, 7 elements, 86.32 mm, f/4.2. Optiland 0.7.1.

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
    (132.704, 4.0, 1.51633),  # 1
    (49.5, 22.47, None),
    (93.927, 7.95, 1.69895),
    (-326.91, 0.2, None),
    (153.193, 2.6, 1.62299),  # 5
    (32.26, 33.0, None),
    (INF, 24.56, None),
    (50.597, 5.0, 1.51633),
    (71.406, 13.65, None),
    (-212.394, 2.3, 1.834),  # 10
    (62.858, 10.4, 1.51633),
    (-62.858, 0.2, None),
    (319.849, 7.2, 1.51633),
    (-71.648, 181.278413, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5303088A/example-1")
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
