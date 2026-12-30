"""Endoscope objective, 4 elements, 1 mm, f/4.28. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 0.5392, 1.883),  # 1
    (1.4109, 0.7483, None),
    (INF, 0.5392, 1.51633),
    (INF, 0.0539, None),
    (INF, 3.123, 1.51633),  # 5
    (INF, 0.0, None),
    (INF, 0.0809, None),
    (4.7542, 1.4154, 1.7725),
    (-3.7982, 0.0809, None),
    (INF, 0.8087, 1.521),  # 10
    (INF, 0.1078, None),
    (3.4342, 1.7847, 1.72916),
    (-1.1903, 0.5256, 1.8081),
    (INF, 0.754, None),
    (INF, 0.4718, 1.51633),  # 15
    (INF, 0.0135, 1.513),
    (INF, 0.5392, 1.61062),
    (INF, -0.049984, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9775494B2/example-14")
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
