"""Camera lens, 9 elements, 300 mm, f/5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (93.92, 4.0, 1.72),  # 1
    (205.05, 0.09, None),
    (95.32, 6.0, 1.60562),
    (-194.72, 0.09, None),
    (-202.36, 3.0, 1.72),  # 5
    (141.0, 96.31, None),
    (218.37, 2.0, 1.755),
    (55.82, 2.6, None),
    (131.62, 4.0, 1.53256),
    (-90.25, 0.09, None),  # 10
    (-118.96, 2.0, 1.755),
    (395.84, 21.01, None),
    (69.01, 3.0, 1.757),
    (207.19, 3.53, None),
    (-52.22, 2.0, 1.58267),  # 15
    (603.9, 4.88, None),
    (75.77, 3.0, 1.757),
    (467.71, 93.298345, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4974950A/example-1")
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
