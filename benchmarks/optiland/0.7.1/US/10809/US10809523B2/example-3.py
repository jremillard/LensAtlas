"""Endoscope objective, 3 elements, 0.336 mm, f/4.182. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 5
EPD = 0.017  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 0.21, 1.77066),  # 1
    (0.408, 0.05, None),
    (INF, 0.03, None),
    (INF, 0.36, 1.523),
    (INF, 0.01, None),  # 5
    (INF, 0.35, 1.88815),
    (-0.374, 0.3, None),
    (2.963, 0.3, 1.51825),
    (INF, 0.02, 1.50688),
    (INF, 0.3, 1.6135),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10809523B2/example-3")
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
