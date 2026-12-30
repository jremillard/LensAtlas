"""Relay for a rigid endoscope, 1:1, symmetric, with rod lenses. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (-32.1, 0.9, 1.81),  # 1
    (-3.6, 0.7, 1.57),
    (INF, 19.5, 1.55),
    (INF, 0.6, 1.53),
    (9.9, 0.6, 1.85),  # 5
    (3.0, 1.0, 1.835),
    (-27.3, 11.2, None),
    (27.3, 1.0, 1.835),
    (-3.0, 0.6, 1.85),
    (-9.9, 0.6, 1.53),  # 10
    (INF, 19.5, 1.55),
    (INF, 0.7, 1.57),
    (3.6, 0.9, 1.81),
    (32.1, 2.584654, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US5461509A/table-3")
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
