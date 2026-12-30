"""Symmetrical wide copier lens with even light, f/10, ten elements, table B. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it
DISTANCE = 257.417  # of the object

ROWS = [  # radius, thickness, index
    (67.436112, 6.582286, 1.6727),  # 1
    (80.307693, 0.1, None),
    (68.98133, 2.4, 1.60311),
    (35.845191, 38.233828, None),
    (62.091592, 6.975, 1.834),  # 5
    (128.83068, 0.803556, None),
    (447.534231, 3.035434, 1.6727),
    (50.443979, 14.696875, 1.60729),
    (INF, 1.0, None),
    (INF, 1.0, None),  # 10
    (INF, 14.696875, 1.60729),
    (-50.443979, 3.035434, 1.6727),
    (-447.534231, 0.803556, None),
    (-128.83068, 6.975, 1.834),
    (-62.091592, 38.233828, None),  # 15
    (-35.845191, 2.4, 1.60311),
    (-68.98133, 0.1, None),
    (-80.307693, 6.582286, 1.6727),
    (-67.436112, 257.4178, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4783157A/table-b")
    lens.surfaces.add(index=0, thickness=distance)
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
out["total"] = None  # this program cannot calculate it
print(json.dumps(out))
