"""Wide-angle camera lens without ghost images, f/2.4, example 1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.091  # no value depends on it

ROWS = [  # radius, thickness, index
    (15.066, 1.0, 1.773),  # 1
    (5.203, 3.4, None),
    (INF, 0.8, 1.618),
    (3.711, 7.9, None),
    (6.193, 1.25, 1.847),  # 5
    (16.321, 0.16, None),
    (INF, 2.31, None),
    (13.748, 2.3, 1.618),
    (-2.898, 0.5, 1.923),
    (-7.347, 0.1, None),  # 10
    (8.783, 1.75, 1.623),
    (-34.902, 2.0, None),
    (INF, 0.5, 1.517),
    (INF, 2.51, None),
    (INF, 0.4, 1.517),  # 15
    (INF, 0.13, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8873167B2/example-1")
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
