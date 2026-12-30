"""Projection lens for a micromirror panel, 12 mm, table 1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.6  # no value depends on it
DISTANCE = 858.53  # of the object

ROWS = [  # radius, thickness, index
    (111.521, 3.0, 1.84666),  # 1
    (34.388, 15.39, None),
    (-164.587, 7.2, 1.84666),
    (-51.975, 2.5, 1.713),
    (51.975, 7.5, None),  # 5
    (-189.512, 10.0, 1.84666),
    (-53.362, 22.17, None),
    (-211.041, 9.98, 1.63854),
    (-45.545, 40.16, None),
    (INF, 6.3, None),  # 10
    (-13.167, 2.0, 1.84666),
    (40.975, 6.56, 1.48749),
    (-14.646, 0.3, None),
    (INF, 5.3, 1.62299),
    (-30.742, 0.3, None),  # 15
    (-200.005, 5.61, 1.64769),
    (-60.877, 0.3, None),
    (159.999, 5.87, 1.71736),
    (-46.522, 10.43, None),
    (INF, 23.0, 1.51633),  # 20
    (INF, 2.75, None),
    (INF, 3.0, 1.51633),
    (INF, 0.0, None),  # 23
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6522453B2/table-1")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS, distance=DISTANCE)
out["bf"] = focus(lens)
print(json.dumps(out))
