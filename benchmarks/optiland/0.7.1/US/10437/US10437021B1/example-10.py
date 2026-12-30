"""Camera lens, 9 elements, 18.6 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.93  # no value depends on it

ROWS = [  # radius, thickness, index
    (-74.74, 1.0, 1.64),  # 1
    (17.58, 7.31, None),
    (-15.23, 7.5, 1.76),
    (-20.29, 0.39, None),
    (40.45, 4.2, 2.0),  # 5
    (-170.45, 19.13, None),
    (INF, 0.0, None),
    (52.39, 3.5, 1.68),
    (-23.2, 0.75, 1.85),
    (16.38, 4.2, 1.62),  # 10
    (-44.93, 0.1, None),
    (17.56, 6.0, 1.8),
    (17.05, 11.53, None),
    (35.36, 5.25, 1.92),
    (-18.2, 2.4, 1.95),  # 15
    (INF, 2.0, None),
    (INF, 0.5, 1.52),
    (INF, 8.17, None),
    (INF, 0.7, 1.52),
    (INF, 0.4, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10437021B1/example-10")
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
