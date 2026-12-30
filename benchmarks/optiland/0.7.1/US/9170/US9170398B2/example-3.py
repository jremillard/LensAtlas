"""Camera lens, 7 elements, 16 mm, f/1.43. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.8  # no value depends on it

ROWS = [  # radius, thickness, index
    (21.675, 2.47, 1.7725),  # 1
    (235.573, 0.3, None),
    (10.694, 2.49, 1.51742),
    (6.35, 5.12, None),
    (INF, 2.77, None),  # 5
    (-6.946, 3.2, 1.80518),
    (509.112, 3.25, 1.7725),
    (-10.808, 0.3, None),
    (80.386, 2.7, 1.834),
    (-23.263, 0.3, None),  # 10
    (20.921, 3.0, 1.84666),
    (11.085, 0.99, None),
    (12.51, 3.45, 1.713),
    (224.93, 9.75, None),
    (INF, 0.75, 1.51633),  # 15
    (INF, 0.500377, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9170398B2/example-3")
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
