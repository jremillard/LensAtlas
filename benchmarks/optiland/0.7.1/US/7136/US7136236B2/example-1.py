"""Fisheye lens with relay, 12 elements, 1.35 mm, f/2.27. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.068  # no value depends on it

ROWS = [  # radius, thickness, index
    (5.805, 1.0, 1.883),  # 1
    (2.908, 2.5, None),
    (9.004, 0.9, 1.7725),
    (1.89, 1.0, None),
    (4.002, 1.2, 1.72825),  # 5
    (6.991, 1.5, None),
    (INF, 1.5, None),
    (-4.021, 0.9, 1.7725),
    (-2.28, 0.2, None),
    (3.771, 1.4, 1.72916),  # 10
    (-2.132, 1.4, 1.69895),
    (29.857, 2.25, None),
    (INF, 2.25, None),
    (-8.175, 1.55, 1.69895),
    (-4.16, 3.5, None),  # 15
    (13.083, 1.7, 1.58913),
    (-34.244, 5.5, None),
    (INF, 5.0, None),
    (-171.745, 1.4, 1.78472),
    (4.966, 1.6, 1.72916),  # 20
    (8.754, 1.0, None),
    (49.792, 1.4, 1.72916),
    (-10.237, 0.02, None),
    (7.151, 1.7, 1.58913),
    (-78.839, 3.2, None),  # 25
    (INF, 3.5, 1.51633),
    (INF, 3.5, 1.51633),
    (INF, 2.5, None),
    (INF, 3.0, 1.51633),
    (INF, 1.1578, None),  # 30
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7136236B2/example-1")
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
