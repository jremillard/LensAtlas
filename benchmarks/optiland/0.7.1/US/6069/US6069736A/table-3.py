"""Relay lens that steadies the picture, 1.26 times, f/2, table 3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it
DISTANCE = 9.309  # of the object

ROWS = [  # radius, thickness, index
    (108.765, 5.0, 1.83481),  # 1
    (-30.0, 2.873, None),
    (15.842, 4.194, 1.7725),
    (-60.915, 1.1, 1.6398),
    (11.218, 6.398, None),  # 5
    (-8.402, 2.441, 1.71736),
    (-844.136, 6.418, 1.618),
    (-13.682, 1.0, None),
    (-272.821, 4.345, 1.804),
    (-27.855, 1.0, None),  # 10
    (INF, 0.0, None),
    (30.808, 7.85, 1.7725),
    (209.807, 15.658, None),
    (-28.609, 4.3, 1.84666),
    (25.243, 8.252, None),  # 15
    (129.244, 7.2, 1.618),
    (-23.629, 0.761, None),
    (26.758, 7.4, 1.713),
    (202.322, 0.0, None),
    (INF, 3.5, 1.51633),  # 20
    (INF, 20.58015, None),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6069736A/table-3")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
out["image"] = focus(lens)
print(json.dumps(out))
