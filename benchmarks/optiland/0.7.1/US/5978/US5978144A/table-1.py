"""Monocular, 7.7 times, 21 mm, prior art. Optiland 0.7.1.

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
    (46.291, 4.4, 1.5163),  # 1
    (-35.123, 2.1, 1.6199),
    (-153.46, 28.833, None),
    (INF, 8.0, None),
    (INF, 19.99, 1.5163),  # 5
    (INF, 0.5, None),
    (INF, 35.72, 1.5163),
    (INF, 9.296, None),
    (123.59, 1.3, 1.80608),
    (10.304, 6.1, 1.5891),  # 10
    (-14.356, 0.45, None),
    (13.614, 3.9, 1.6568),
    (-35.617, 11.3, None),
    (INF, 0.0, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US5978144A/table-1")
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
out["fob"] = focal_length(build(ROWS[0:3]))
out["foc"] = focal_length(build(ROWS[8:13]))
out["angular_magnification"] = None  # this program cannot calculate it
print(json.dumps(out))
