"""Wide-angle lens, 8 elements, 1 mm, f/1.24. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (4.587, 0.453, 1.7725),  # 1
    (2.509, 1.084, None),
    (12.252, 0.418, 1.7725),
    (1.859, 2.561, None),
    (-10.397, 0.418, 1.7725),  # 5
    (11.159, 1.46, 1.84666),
    (-4.77, 0.767, None),
    (INF, 1.435, None),
    (9.783, 0.348, 1.84666),
    (2.541, 1.946, 1.51633),  # 10
    (-4.544, 0.07, None),
    (4.803, 0.348, 1.84666),
    (2.666, 1.943, 1.7725),
    (-7.399, 1.633, None),
    (INF, 1.744, 1.51633),  # 15
    (INF, -0.00263, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6038085A/embodiment-2")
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
