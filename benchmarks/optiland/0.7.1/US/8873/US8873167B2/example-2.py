"""Wide-angle camera lens without ghost images, f/2, example 2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.081  # no value depends on it

ROWS = [  # radius, thickness, index
    (13.545, 1.0, 1.804),  # 1
    (4.939, 3.38, None),
    (INF, 0.8, 1.773),
    (3.839, 7.74, None),
    (8.621, 1.36, 1.847),  # 5
    (INF, 1.6, None),
    (INF, 1.51, None),
    (21.189, 2.55, 1.618),
    (-3.006, 0.5, 1.923),
    (-8.007, 0.1, None),  # 10
    (10.76, 1.5, 1.618),
    (-11.633, 2.32, None),
    (INF, 0.7, 1.517),
    (INF, 2.3, None),
    (INF, 0.4, 1.517),  # 15
    (INF, 0.13, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8873167B2/example-2")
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
out["bf"] = focus(lens)
print(json.dumps(out))
