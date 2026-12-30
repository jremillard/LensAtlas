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
EPD = 0.86  # no value depends on it

ROWS = [  # radius, thickness, index
    (73.292, 3.2, 1.6968),  # 1
    (36.999, 11.98, None),
    (154.035, 2.6, 1.6968),
    (48.822, 28.462, None),
    (694.482, 7.023, 1.7859),  # 5
    (-68.468, 0.746, None),
    (199.069, 2.2, 1.58913),
    (38.594, 16.82, None),
    (-108.823, 2.0, 1.58913),
    (71.716, 7.968, None),  # 10
    (48.39, 14.0, 1.5168),
    (-31.239, 0.01, None),
    (-31.239, 3.0, 1.7552),
    (-43.267, 16.081, None),
    (-34.95, 2.496, 1.497),  # 15
    (40.744, 3.805, None),
    (55.002, 5.993, 1.62004),
    (-91.034, 32.163, None),
    (INF, 31.325, None),
    (-6287.043, 5.95, 1.45847),  # 20
    (-36.537, 3.816, None),
    (-30.792, 2.011, 1.8061),
    (-199.818, 0.526, None),
    (82.433, 7.961, 1.497),
    (-49.467, 0.5, None),  # 25
    (134.001, 2.0, 1.7859),
    (46.71, 5.777, None),
    (99.55, 6.168, 1.497),
    (-85.822, 0.3, None),
    (72.374, 6.149, 1.497),  # 30
    (-135.245, 9.3, None),
    (INF, 70.0, 1.5168),
    (INF, 3.0, None),
    (INF, 3.0, 1.50847),
    (INF, 2.6458, None),  # 35
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8345357B2/example-3")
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
