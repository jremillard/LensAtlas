"""Zoom lens, 10 elements, 10.3 to 29.1 mm, f/2.5 to 2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.52  # no value depends on it

POSITIONS = {  # d5, d11, d12, d20, d22
    1: (0.79, 11.05, 1.67, 2.8, 4.379058),
    2: (6.84, 5.0, 0.72, 3.75, 4.380706),
    3: (10.54, 1.3, 3.87, 0.6, 4.380545),
}


def rows(d5, d11, d12, d20, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (23.819, 1.2, 1.80518),  # 1
        (17.295, 3.8, 1.60311),
        (73.356, 0.15, None),
        (20.759, 2.8, 1.7725),
        (55.2, d5, None),  # 5
        (1809.437, 0.8, 1.83481),
        (7.259, 2.16, None),
        (-72.686, 0.8, 1.804),
        (32.827, 0.15, None),
        (11.764, 1.9, 1.84666),  # 10
        (20.831, d11, None),
        (INF, d12, None),
        (67.738, 2.0, 1.834),
        (-19.127, 0.15, None),
        (6.988, 2.5, 1.62299),  # 15
        (69.322, 0.25, None),
        (-77.585, 2.6, 1.84666),
        (6.264, 1.95, None),
        (16.826, 2.0, 1.7725),
        (-23.952, d20, None),  # 20
        (INF, 6.0, 1.51633),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5103343A/example-1")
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
