"""Lens for measuring light directions, 4.794 mm, up to 80.5 degrees. Optiland 0.7.1.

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
    (-5.075, 5.384, 1.8467),  # 1
    (-7.259, 0.2, None),
    (-14.509, 4.535, 1.7995),
    (-12.05, 0.2, None),
    (-57.464, 4.386, 1.834),  # 5
    (-24.879, 40.0, None),
    (72.754, 10.0, 1.7729),
    (-169.608, 14.427, None),
    (50.168, 10.0, 1.8216),
    (24.704, 18.833, None),  # 10
    (48.264, 6.568, 1.8467),
    (-2727.39, 89.588, None),
    (INF, 1.0, None),
    (-20.861, 10.0, 1.7292),
    (-8.89, 10.0, 1.8467),  # 15
    (-23.838, 0.2, None),
    (40.85, 2.32, 1.755),
    (-116.183, 25.0, None),
    (INF, 15.041, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US12298240B2/example-3-angles")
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
out["f1"] = focal_length(build(ROWS[0:6]))
out["fB1"] = None  # this program cannot calculate it
out["fB"] = None  # this program cannot calculate it
print(json.dumps(out))
