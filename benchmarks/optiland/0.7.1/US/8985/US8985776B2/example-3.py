"""Projection lens, 6 elements, 17.29 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.86  # no value depends on it

ROWS = [  # radius, thickness, index
    (9.1, 6.81, 1.84666),  # 1
    (4.23, 2.413, None),
    (11.06, 4.55, 1.6935),
    (-4.77, 0.54, 1.5927),
    (9.67, 2.38, None),  # 5
    (-9.7, 1.81, 1.6516),
    (-8.26, 0.1, None),
    (54.79, 3.79, 1.618),
    (-10.34, 0.5, None),
    (INF, 0.7, 1.51007),  # 10
    (INF, 12.41, None),
    (20.89, 1.6, 1.84666),
    (48.92, 0.8, None),
    (INF, 0.62, 1.51007),
    (INF, 0.0, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8985776B2/example-3")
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
