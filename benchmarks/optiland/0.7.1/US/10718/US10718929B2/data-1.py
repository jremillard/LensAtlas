"""Telephoto lens, 16 elements, 294 mm, f/2.91. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (142.636, 10.36, 1.618),  # 1
    (803.414, 87.02, None),
    (64.05, 11.52, 1.43387),
    (-4275.797, 0.53, None),
    (-789.539, 1.2, 1.8061),  # 5
    (61.251, 0.25, None),
    (55.129, 9.48, 1.43387),
    (293.161, 5.47, None),
    (67.158, 3.97, 1.89286),
    (114.029, 0.15, None),  # 10
    (47.312, 1.4, 1.83481),
    (30.444, 10.09, 1.43875),
    (113.939, 5.13, None),
    (INF, 3.69, None),
    (567.43, 1.2, 1.603),  # 15
    (43.779, 16.52, None),
    (93.335, 1.2, 1.89286),
    (58.681, 4.9, 1.497),
    (-115.284, 5.67, None),
    (80.365, 4.02, 1.85025),  # 20
    (-65.106, 1.2, 1.62299),
    (28.801, 4.48, None),
    (-49.796, 1.2, 1.7725),
    (83.318, 3.95, None),
    (94.977, 2.93, 1.69895),  # 25
    (-154.696, 5.82, None),
    (59.25, 1.2, 1.94595),
    (40.611, 6.51, 1.66565),
    (-262.154, 4.96, None),
    (INF, 2.2, 1.51633),  # 30
    (INF, 58.94, None),  # 31
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10718929B2/data-1")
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
# From surface 29, the last one with power, with the plates as thickness / index.
out["bf"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in ROWS[28:-1])
print(json.dumps(out))
