"""Viewfinder with relay lens. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (5458.52, 2.6, 1.49171),  # 1
    (-8.017, 9.09, None),
    (8.017, 2.6, 1.49171),
    (-5458.52, 32.72, None),
    (15.012, 0.72, 1.58347),  # 5
    (4.807, 0.15, None),
    (4.936, 2.5, 1.49171),
    (-11.802, 27.67, None),
    (12.135, 2.4, 1.49171),
    (INF, 22.07, None),  # 10
    (389.49, 1.8, 1.49171),
    (-19.154, 0.15, None),
    (19.154, 1.8, 1.49171),
    (-389.49, 16.0, None),
    (INF, 0.0, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US4964686A/example-6")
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
