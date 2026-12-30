"""Endoscope objective, 5 elements, 0.975 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.049  # no value depends on it
DISTANCE = 2.927  # of the object

ROWS = [  # radius, thickness, index
    (INF, 0.223, 1.768),  # 1
    (0.831, 0.404, None),
    (-1.873, 0.264, 1.883),
    (-1.845, 0.039, None),
    (INF, 0.023, None),  # 5
    (INF, 0.33, None),
    (INF, 0.701, 1.883),
    (-1.125, 0.046, None),
    (3.066, 0.752, 1.518),
    (-0.894, 0.231, 1.923),  # 10
    (-3.185, 0.739, None),
    (INF, 0.239, 1.523),
    (INF, 0.023, None),
    (INF, 0.239, 1.51),
    (INF, 0.039, None),  # 15
    (INF, 0.385, 1.516),
    (INF, 0.015, 1.51),
    (INF, 0.501, 1.506),
    (INF, 0.0, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8724230B2/example-4-close-up")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["bf"] = focus(lens)
print(json.dumps(out))
