"""Telephoto lens, 9 elements, 293.1 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (140.152, 14.8, 1.497),  # 1
    (-1148.125, 2.0, None),
    (111.252, 11.8, 1.497),
    (440.0, 10.33, None),
    (INF, 5.5, 1.72047),  # 5
    (180.59, 49.79, None),
    (86.7, 3.0, 1.79952),
    (42.69, 14.5, 1.62041),
    (496.238, 9.73, None),
    (-585.886, 5.0, 1.80518),  # 10
    (-97.81, 3.2, 1.58875),
    (50.63, 60.11, None),
    (96.2, 6.6, 1.6968),
    (-80.0, 2.7, 1.53172),
    (113.576, 8.67, None),  # 15
    (INF, 2.0, 1.51633),
    (INF, 71.987201, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5629799A/table-15d")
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
