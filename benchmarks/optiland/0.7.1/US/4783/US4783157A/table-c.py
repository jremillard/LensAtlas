"""Symmetrical wide copier lens with even light, f/10, ten elements, table C. Optiland 0.7.1.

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
DISTANCE = 269.24  # of the object

ROWS = [  # radius, thickness, index
    (89.640958, 6.582286, 1.6727),  # 1
    (111.178381, 0.1, None),
    (60.075936, 2.4, 1.60311),
    (31.913736, 25.960165, None),
    (47.799041, 6.975, 1.834),  # 5
    (78.903395, 1.248697, None),
    (239.375238, 3.035434, 1.6727),
    (44.508344, 14.696875, 1.60729),
    (INF, 1.0, None),
    (INF, 1.0, None),  # 10
    (INF, 14.696875, 1.60729),
    (-44.508344, 3.035434, 1.6727),
    (-239.375238, 1.248697, None),
    (-78.903395, 6.975, 1.834),
    (-47.799041, 25.960165, None),  # 15
    (-31.913736, 2.4, 1.60311),
    (-60.075936, 0.1, None),
    (-111.178381, 6.582286, 1.6727),
    (-89.640958, 269.2401, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4783157A/table-c")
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
