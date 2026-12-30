"""Viewfinder, angular magnification 0.55. Optiland 0.7.1.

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
    (5032.0, 2.6, 1.49171),  # 1
    (-8.086, 9.05, None),
    (8.086, 2.6, 1.49171),
    (-5032.0, 29.78, None),
    (10.078, 0.8, 1.84666),  # 5
    (6.343, 0.15, None),
    (6.986, 2.45, 1.49171),
    (-11.8, 25.07, None),
    (11.091, 2.4, 1.49171),
    (-5032.0, 23.13, None),  # 10
    (144.93, 1.8, 1.49171),
    (-20.709, 0.15, None),
    (20.709, 1.8, 1.49171),
    (-144.93, 0.0, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US4964686A/example-5")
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
out["fp"] = focal_length(build(ROWS[6:8]))
out["fn"] = focal_length(build(ROWS[4:6]))
print(json.dumps(out))
