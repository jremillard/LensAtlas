"""Camera lens, 7 elements, 87.78 mm, f/4.5. Optiland 0.7.1.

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
    (104.161, 3.5, 1.60311),  # 1
    (45.834, 5.86, None),
    (91.368, 6.9, 1.74077),
    (-439.23, 0.2, None),
    (126.922, 2.5, 1.713),  # 5
    (32.094, 42.04, None),
    (INF, 12.64, None),
    (50.938, 7.0, 1.51633),
    (76.7, 13.84, None),
    (-140.254, 2.5, 1.834),  # 10
    (65.243, 11.37, 1.51633),
    (-55.187, 0.2, None),
    (211.026, 8.47, 1.51633),
    (-74.62, 185.305712, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5303088A/example-3")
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
