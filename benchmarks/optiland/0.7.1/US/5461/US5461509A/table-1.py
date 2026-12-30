"""Relay for a rigid endoscope, 1:1, symmetric, without rod lenses. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (-6.39, 0.6, 1.53),  # 1
    (-83.7, 1.0, 1.79),
    (-6.89, 19.5, None),
    (17.18, 0.6, 1.71),
    (7.3, 1.0, 1.59),  # 5
    (-37.01, 12.3, None),
    (37.01, 1.0, 1.59),
    (-7.3, 0.6, 1.71),
    (-17.18, 19.5, None),
    (6.89, 1.0, 1.79),  # 10
    (83.7, 0.6, 1.53),
    (6.39, 2.698972, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US5461509A/table-1")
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
out["f_FLD"] = focal_length(build(ROWS[0:3]))
print(json.dumps(out))
