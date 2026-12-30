"""Endoscope objective, 6 elements, 1 mm, f/4.14. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 0.1916, 1.883),  # 1
    (0.8922, 0.7185, None),
    (INF, 0.479, 1.53172),
    (INF, 0.1311, None),
    (4.2672, 0.8033, 1.5927),  # 5
    (-1.0861, 0.1437, 1.53113),
    (-1.7294, 0.3832, None),
    (-2.0397, 0.2277, 1.53113),
    (2.8566, 0.6946, None),
    (2.9876, 0.4431, 1.6223),  # 10
    (-0.6606, 0.1437, 1.80518),
    (-1.2579, 0.1214, None),
    (INF, 0.1198, 1.51633),
    (INF, 4.5503, 1.8061),
    (INF, 0.6991345, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US4986642A/embodiment-2")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
out["f_g1"] = focal_length(build(ROWS[0:2]))
print(json.dumps(out))
