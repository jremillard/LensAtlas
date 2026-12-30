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
    (INF, 0.2516, 1.883),  # 1
    (0.7628, 0.6775, None),
    (INF, 0.0841, None),
    (-4.322, 0.3485, 1.883),
    (-2.3317, 0.2914, None),  # 5
    (-1.529, 0.4841, 1.883),
    (-1.341, 0.2509, None),
    (-14.1643, 0.3607, 1.883),
    (-17.2905, 0.1895, None),
    (INF, 0.5222, None),  # 10
    (2.1889, 0.6225, 1.51823),
    (-4.1376, 0.3633, None),
    (5.2905, 1.0154, 1.48749),
    (-1.1207, 0.3145, 1.92286),
    (-2.9312, 0.0629, None),  # 15
    (INF, 0.3899, 1.514),
    (INF, 0.0377, None),
    (INF, 0.3899, 1.523),
    (INF, 0.506, None),
    (INF, 0.6289, 1.51633),  # 20
    (INF, 0.0126, 1.513),
    (INF, 0.3773, 1.506),  # 22
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9182585B2/lens-table-5")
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
