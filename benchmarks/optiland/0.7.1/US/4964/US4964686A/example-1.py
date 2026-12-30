"""Viewfinder, angular magnification 0.48. Optiland 0.7.1.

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
    (33.14, 2.0, 1.49171),  # 1
    (-9.63, 9.43, None),
    (7.79, 4.28, 1.49171),
    (INF, 31.4, None),
    (25.85, 0.72, 1.84666),  # 5
    (7.24, 2.43, 1.7725),
    (-22.44, 29.0, None),
    (10.62, 3.2, 1.49171),
    (INF, 24.86, None),
    (INF, 1.5, 1.49171),  # 10
    (-20.0, 0.15, None),
    (20.0, 1.5, 1.49171),
    (INF, 16.0, None),
    (INF, 0.0, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US4964686A/example-1")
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
out["ff"] = focal_length(build(ROWS[7:9]))
print(json.dumps(out))
