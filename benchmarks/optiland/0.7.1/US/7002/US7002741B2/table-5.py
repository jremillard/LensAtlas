"""Relay for a rigid endoscope made from glass balls, 1:1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.43  # no value depends on it
DISTANCE = 5.309  # of the object
OBJECT_INDEX = 1.62004

ROWS = [  # radius, thickness, index
    (-5.309, 6.89, None),  # 1
    (6.923, 1.2, 1.6405),
    (-1.693, 2.4, 1.65844),
    (1.693, 1.2, 1.6405),
    (-6.923, 6.89, None),  # 5
    (5.309, 5.309, 1.62004),  # 6
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US7002741B2/table-5")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS, distance=DISTANCE, front=OBJECT_INDEX)
out["bf"] = focus(lens)
print(json.dumps(out))
