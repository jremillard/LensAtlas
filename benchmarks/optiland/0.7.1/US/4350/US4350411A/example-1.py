"""Transfer lens of a cockpit display, 8 elements, f/1.02. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (707.31, 5.319, 1.80518),  # 1
    (124.264, 24.095, None),
    (630.258, 32.653, 1.691),
    (-163.861, 155.839, None),
    (451.613, 6.636, 1.80518),  # 5
    (158.646, 51.876, 1.5168),
    (-167.162, 2.37, None),
    (167.162, 52.245, 1.62041),
    (-517.39, 7.953, 1.62004),
    (1129.909, 189.598, None),  # 10
    (-103.884, 7.637, 1.5168),
    (-158.646, 38.13, None),
    (-103.884, 8.874, 1.5168),
    (-158.646, 149.982, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4350411A/example-1")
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
