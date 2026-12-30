"""Endoscope objective, 5 elements, 1 mm, f/4.59. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 7
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 0.3819, 1.88815),  # 1
    (1.0411, 0.9072, None),
    (INF, 0.9547, 1.523),
    (INF, 0.3182, None),
    (7.1604, 1.5912, 1.88815),  # 5
    (-2.5519, 0.0477, None),
    (INF, 0.0477, None),
    (INF, 0.8548, None),
    (4.3737, 1.4798, 1.88815),
    (-1.5573, 0.5569, 1.97189),  # 10
    (INF, 0.5137, None),
    (8.8633, 0.7956, 1.51825),
    (INF, 0.0159, 1.515),
    (INF, 0.7956, 1.6135),
    (INF, 0.0, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12032153B2/example-4")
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
