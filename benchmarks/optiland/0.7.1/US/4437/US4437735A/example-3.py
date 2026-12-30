"""Wide-angle lens, 13 elements, 100 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (184.76, 31.71, 1.618),  # 1
    (439.81, 0.73, None),
    (132.49, 7.8, 1.7725),
    (56.06, 32.0, None),
    (179.46, 5.85, 1.82249),  # 5
    (64.15, 15.89, None),
    (196.34, 13.66, 1.80518),
    (-1137.68, 4.88, None),
    (215.95, 4.88, 1.7725),
    (96.96, 10.51, None),  # 10
    (162.98, 17.07, 1.80518),
    (-324.22, 33.25, 1.4954),
    (-78.04, 8.29, None),
    (2233.96, 24.39, 1.79952),
    (-63.41, 4.88, 1.8061),  # 15
    (204.84, 14.2, None),
    (-139.35, 4.88, 1.883),
    (146.34, 24.39, 1.497),
    (-121.89, 0.73, None),
    (1772.8, 19.51, 1.7725),  # 20
    (-172.03, 0.73, None),
    (-2469.11, 20.49, 1.7725),
    (-181.21, 178.048816, None),  # 23
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4437735A/example-3")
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
