"""Projection lens, four elements. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 1.0  # no value depends on it
DISTANCE = 909.0  # of the object

ROWS = [  # radius, thickness, index
    (25.25499, 12.5, 1.62041),  # 1
    (32.98193, 17.5604, None),
    (INF, 8.639082, None),
    (-13.55623, 8.940455, 1.755201),
    (-20.87062, 1.0, None),  # 5
    (INF, 12.5, 1.62041),
    (-43.81359, 51.76006, None),
    (93.72847, 12.6, 1.743972),
    (INF, 4.5, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7626764B2/embodiment-2")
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
lens = build(ROWS, distance=DISTANCE)
out["image"] = focus(lens)
radius, thickness, index = ROWS[7]
out["f4"] = focal_length(build([(radius, thickness, index), (ROWS[8][0], 0.0, None)]))
print(json.dumps(out))
