"""Lens, 10 elements, 15.7346 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.79  # no value depends on it

ROWS = [  # radius, thickness, index
    (63.3846, 8.4675, 1.5168),  # 1
    (163.7895, 0.2597, None),
    (37.9386, 7.9221, 1.717),
    (15.931, 7.8442, None),
    (INF, 2.4935, 1.71299),  # 5
    (18.2839, 16.0779, None),
    (44.2059, 1.0, 1.79952),
    (13.0, 6.8182, 1.79952),
    (-106.5063, 14.4675, None),
    (INF, 5.7403, None),  # 10
    (-147.6468, 6.0779, 1.52249),
    (-37.6592, 0.2597, None),
    (158.2462, 7.7403, 1.497),
    (-18.5325, 2.1039, 1.78472),
    (-45.2705, 0.2597, None),  # 15
    (37.0662, 7.4805, 1.71299),
    (-86.9481, 2.2078, 1.76182),
    (INF, 5.1948, None),
    (INF, 1.2987, 1.51633),
    (INF, 19.4878, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11415784B2/example-3")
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
