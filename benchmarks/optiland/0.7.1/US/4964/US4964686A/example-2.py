"""Viewfinder, angular magnification 0.56. Optiland 0.7.1.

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
    (INF, 1.8, 1.7725),  # 1
    (-12.44, 9.6, None),
    (7.85, 2.8, 1.49171),
    (-148.41, 28.89, None),
    (17.85, 0.8, 1.84666),  # 5
    (7.27, 2.6, 1.713),
    (-18.74, 25.07, None),
    (11.09, 2.4, 1.49171),
    (INF, 22.01, None),
    (144.93, 1.8, 1.49171),  # 10
    (-20.7, 0.15, None),
    (20.7, 1.8, 1.49171),
    (-144.93, 0.0, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US4964686A/example-2")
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
out["ft"] = focal_length(build(ROWS[0:4]))
out["fr"] = focal_length(build(ROWS[4:7]))
out["fe"] = focal_length(build(ROWS[9:13]))
print(json.dumps(out))
