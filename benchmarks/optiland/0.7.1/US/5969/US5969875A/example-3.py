"""Projection lens for a liquid crystal projector, 11 elements, 24.74 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 20
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (80.59, 14.8, 1.51633),  # 1
    (-635.78, 0.2, None),
    (50.74, 3.2, 1.60311),
    (28.56, 14.22, None),
    (-81.18, 2.5, 1.60311),  # 5
    (28.33, 9.73, None),
    (-2841.95, 6.0, 1.51633),
    (-49.86, 10.06, None),
    (-45.19, 2.0, 1.7859),
    (45.19, 3.5, None),  # 10
    (65.34, 8.5, 1.84666),
    (-65.34, 8.9, None),
    (-27.75, 9.95, 1.60311),
    (-31.43, 14.2, None),
    (-171.95, 2.5, 1.84666),  # 15
    (46.32, 11.8, 1.6968),
    (-64.7, 0.2, None),
    (97.85, 6.55, 1.6968),
    (-129.69, 15.0, None),
    (INF, 59.0, None),  # 20
    (32.36, 8.0, 1.51633),
    (INF, 9.4513, None),  # 22
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US5969875A/example-3")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["f2"] = focal_length(build(ROWS[20:22]))
out["f1"] = focal_length(build(ROWS[0:19]))
print(json.dumps(out))
