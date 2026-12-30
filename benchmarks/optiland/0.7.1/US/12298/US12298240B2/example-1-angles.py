"""Lens for measuring light directions, 4.86 mm, up to 80.9 degrees. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.24  # no value depends on it

ROWS = [  # radius, thickness, index
    (-6.517, 6.814, 1.8467),  # 1
    (-8.251, 0.2, None),
    (-22.577, 4.522, 1.7995),
    (-15.16, 0.2, None),
    (-334.497, 4.137, 1.834),  # 5
    (-38.094, 40.0, None),
    (52.724, 5.68, 1.834),
    (348.608, 8.715, None),
    (42.136, 10.0, 1.788),
    (20.459, 8.237, None),  # 10
    (32.593, 10.0, 1.8467),
    (98.88, 102.751, None),
    (INF, 3.403, None),
    (293.946, 3.203, 1.7292),
    (-19.202, 1.0, 1.8467),  # 15
    (-53.888, 0.2, None),
    (29.223, 1.948, 1.755),
    (89.68, 25.0, None),
    (INF, 14.87, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US12298240B2/example-1-angles")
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
out["f1"] = focal_length(build(ROWS[0:6]))
out["fB1"] = None  # this program cannot calculate it
print(json.dumps(out))
