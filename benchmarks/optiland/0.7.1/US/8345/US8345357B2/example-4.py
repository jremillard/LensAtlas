"""Projection lens, 15 elements, 17.1 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 19
EPD = 0.87  # no value depends on it

ROWS = [  # radius, thickness, index
    (69.577, 3.2, 1.6968),  # 1
    (35.806, 12.599, None),
    (157.415, 2.6, 1.6968),
    (52.294, 23.11, None),
    (251.239, 8.088, 1.7859),  # 5
    (-75.779, 0.7, None),
    (155.204, 2.2, 1.58913),
    (35.478, 13.511, None),
    (-76.268, 4.0, 1.58913),
    (73.145, 8.925, None),  # 10
    (50.075, 14.0, 1.5168),
    (-30.345, 0.01, None),
    (-30.345, 3.344, 1.7552),
    (-42.752, 18.364, None),
    (-37.558, 2.493, 1.497),  # 15
    (37.787, 5.671, None),
    (56.897, 6.034, 1.62004),
    (-83.594, 31.155, None),
    (INF, 30.375, None),
    (745.999, 6.874, 1.48749),  # 20
    (-35.966, 3.772, None),
    (-30.668, 2.007, 1.8061),
    (-275.287, 0.578, None),
    (73.062, 8.393, 1.45847),
    (-48.29, 0.5, None),  # 25
    (198.979, 2.0, 1.7859),
    (47.507, 5.55, None),
    (97.178, 6.296, 1.497),
    (-82.6, 0.3, None),
    (69.063, 6.381, 1.497),  # 30
    (-127.704, 9.3, None),
    (INF, 70.0, 1.5168),
    (INF, 3.0, None),
    (INF, 3.0, 1.50847),
    (INF, 3.7987, None),  # 35
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8345357B2/example-4")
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
