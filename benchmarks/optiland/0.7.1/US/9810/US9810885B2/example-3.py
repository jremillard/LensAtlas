"""Camera lens, 8 elements, 5.35 mm, f/1.89. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.27  # no value depends on it

ROWS = [  # radius, thickness, index
    (9.125, 2.4, 1.762),  # 1
    (26.643, 0.1, None),
    (5.947, 2.0, 1.816),
    (2.169, 1.148, None),
    (19.063, 3.2, 1.92286),  # 5
    (57.495, 0.1, None),
    (INF, 0.211, None),
    (-7.276, 0.921, 1.80809),
    (6.591, 1.748, 1.6968),
    (-4.419, 0.316, None),  # 10
    (-31.183, 1.531, 1.762),
    (-6.022, 0.8, 1.5927),
    (-8.095, 0.1, None),
    (12.358, 1.8, 1.6779),
    (-19.778, 3.395, None),  # 15
    (INF, 1.541, 1.51633),
    (INF, 0.1, None),
    (INF, 0.4, 1.51633),
    (INF, 0.220445, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9810885B2/example-3")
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
