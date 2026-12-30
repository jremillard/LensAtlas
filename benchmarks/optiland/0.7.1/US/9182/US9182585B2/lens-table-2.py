"""Endoscope objective, 7 elements, 1 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 0.5069, 1.883),  # 1
    (1.1077, 0.4562, None),
    (INF, 0.2661, None),
    (-2.9644, 0.7604, 1.92286),
    (-5.5764, 0.1267, None),  # 5
    (10.5406, 0.697, 1.84666),
    (-4.7006, 0.4623, None),
    (-8.6485, 0.3168, 1.883),
    (-10.078, 0.0887, None),
    (INF, 1.0139, None),  # 10
    (23.8606, 0.7604, 1.6516),
    (-2.8896, 0.038, None),
    (INF, 0.0887, None),
    (3.3217, 1.0773, 1.58913),
    (-2.1127, 0.4436, 1.92286),  # 15
    (-6.0136, 0.1267, None),
    (INF, 0.038, None),
    (INF, 0.7604, 1.518),
    (INF, 0.5235, None),
    (INF, 0.8872, 1.51633),  # 20
    (INF, 0.0127, 1.513),
    (INF, 0.8872, 1.506),  # 22
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9182585B2/lens-table-2")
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
