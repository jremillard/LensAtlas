"""Camera lens for measuring shapes, 25 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (-50.9, 5.0, 1.487),  # 1
    (52.28, 7.31, None),
    (97.15, 10.0, 1.745),
    (-57.8, 16.01, None),
    (15.84, 5.08, 1.653),  # 5
    (28.77, 0.78, None),
    (16.64, 2.14, 1.755),
    (8.11, 5.0, None),
    (14.65, 4.27, 1.755),
    (10.77, 6.37, None),  # 10
    (-15.52, 5.72, 1.542),
    (-10.68, 1.0, None),
    (INF, 21.86, None),
    (62.16, 3.3, 1.487),
    (-39.64, 1.99, None),  # 15
    (29.17, 4.1, 1.487),
    (759.66, 17.29, None),
    (INF, 1.05, 1.507),
    (INF, 1.11, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US9658056B2/embodiment-2")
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
out["fA"] = focal_length(build(ROWS[0:2]))
out["fB"] = focal_length(build(ROWS[2:4]))
out["pupil"] = None  # this program cannot calculate it
print(json.dumps(out))
