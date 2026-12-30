"""Endoscope objective, 4 elements, 1 mm, f/4.83. Optiland 0.7.1.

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
    (INF, 0.7091, 1.883),  # 1
    (1.5748, 1.2402, None),
    (INF, 0.7091, 1.51633),
    (INF, 0.0709, None),
    (INF, 4.1075, 1.883),  # 5
    (INF, 0.0, None),
    (INF, 0.3344, None),
    (4.7563, 1.4638, 1.755),
    (-4.7563, 0.1064, None),
    (INF, 1.0636, 1.521),  # 10
    (INF, 0.1418, None),
    (2.6909, 1.7969, 1.58913),
    (-2.0324, 0.5318, 1.92286),
    (-12.6152, 0.6184, None),
    (INF, 0.6205, 1.883),  # 15
    (INF, 0.0177, 1.513),
    (INF, 0.7091, 1.61062),
    (INF, -0.038044, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9775494B2/example-10")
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
