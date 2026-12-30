"""Symmetrical wide copier lens with even light, f/10, ten elements, table A. Optiland 0.7.1.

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
DISTANCE = 262.643  # of the object

ROWS = [  # radius, thickness, index
    (100.774602, 6.582286, 1.6727),  # 1
    (125.402157, 0.1, None),
    (62.082748, 5.0, 1.60311),
    (33.350284, 30.06885, None),
    (52.117483, 6.975, 1.834),  # 5
    (88.610023, 1.077705, None),
    (254.540522, 3.035434, 1.6727),
    (46.407658, 14.696875, 1.60729),
    (INF, 1.0, None),
    (INF, 1.0, None),  # 10
    (INF, 14.696875, 1.60729),
    (-46.407658, 3.035434, 1.6727),
    (-254.540522, 1.077705, None),
    (-88.610023, 6.975, 1.834),
    (-52.117483, 30.06885, None),  # 15
    (-33.350284, 5.0, 1.60311),
    (-62.082748, 0.1, None),
    (-125.402157, 6.582286, 1.6727),
    (-100.774602, 262.6423, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4783157A/table-a")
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
