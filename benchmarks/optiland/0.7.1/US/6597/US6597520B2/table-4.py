"""Panorama lens with two mirrors inside glass, for a 1/2" chip, example 4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.073  # no value depends on it

ROWS = [  # radius, thickness, index
    (16.088826, 2.26662, 1.59048),  # 1
    (INF, 4.912728, 1.59048),
    (13.817131, -4.912728, "mirror"),
    (-4.358388, -3.580382, 1.49176),
    (-19.606938, 3.580382, "mirror"),  # 5
    (-4.358388, 4.912728, 1.59048),
    (13.817131, 0.629899, None),
    (5.115189, 0.75, 1.59048),
    (-7.710574, 0.1, None),
    (1.434568, 0.734555, 1.7432),  # 10
    (-3.10159, 0.28, 1.80518),
    (1.991805, 0.075351, None),
    (INF, 1.314989, None),
    (-0.722183, 1.295103, 1.49176),
    (-1.841323, 0.213029, None),  # 15
    (INF, 1.0, 1.5168),
    (INF, 0.5, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6597520B2/table-4")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material="mirror" if index == "mirror" else IdealMaterial(index) if index else "air",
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
lens = build(ROWS)
out["image"] = focus(lens)
print(json.dumps(out))
