"""Zoom lens for a television camera, f = 15.3 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.76  # no value depends on it

ROWS = [  # radius, thickness, index
    (172.36, 4.0, 1.80518),  # 1
    (77.73, 1.2, None),
    (78.88, 17.0, 1.60311),
    (-350.23, 0.2, None),
    (74.78, 10.25, 1.60311),  # 5
    (280.66, 0.82, None),
    (138.98, 1.5, 1.713),
    (25.29, 8.42, None),
    (-35.7, 1.5, 1.713),
    (27.17, 5.0, 1.80518),  # 10
    (235.35, 63.25, None),
    (-38.58, 1.25, 1.7725),
    (50.59, 4.0, 1.80518),
    (-1267.41, 3.5, None),
    (911.99, 4.75, 1.7725),  # 15
    (-36.97, 0.2, None),
    (92.57, 7.5, 1.48749),
    (-30.19, 1.5, 1.80518),
    (-131.0, 0.2, None),
    (44.48, 3.75, 1.60311),  # 20
    (374.88, 41.1, None),
    (29.473, 1.5, 1.80518),
    (17.937, 6.5, None),
    (23.124, 6.0, 1.713),
    (INF, 20.92463, None),  # 25
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US4157211A/fig-5")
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
out["group_front_f"] = focal_length(build(ROWS[0:14]))
out["group_middle_f"] = focal_length(build(ROWS[14:21]))
out["group_rear_f"] = focal_length(build(ROWS[21:25]))
print(json.dumps(out))
