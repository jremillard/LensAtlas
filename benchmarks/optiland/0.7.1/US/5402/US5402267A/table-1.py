"""Lithography lens with a concave mirror, 248 nm, NA 0.52, table 1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.248  # um
STOP = 15  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 77.232  # of the object

ROWS = [  # radius, thickness, index
    (575.01, 25.0, 1.50855),  # 1
    (-493.082, 212.823, None),
    (171.143, 46.0, 1.50855),
    (-386.583, 2.289, None),
    (-961.355, 16.0, 1.50855),  # 5
    (154.896, 59.176, None),
    (-124.348, 14.5, 1.50855),
    (-319.079, 72.017, None),
    (743.787, 43.0, 1.50855),
    (-191.051, 22.341, None),  # 10
    (-155.712, 16.0, 1.50855),
    (-238.213, 2.0, None),
    (INF, 154.0, 1.50855),
    (INF, 12.0, None),
    (-315.267, -12.0, "mirror"),  # 15
    (INF, -77.0, 1.50855),
    (INF, 77.0, "mirror"),
    (INF, 7.527, None),
    (-213.024, 7.8, 1.50855),
    (-293.203, 0.5, None),  # 20
    (117.503, 11.1, 1.50855),
    (1129.495, 0.848, None),
    (76.71, 23.272, 1.50855),
    (56.455, 3.958, None),
    (79.103, 9.745, 1.50855),  # 25
    (-3233.755, 5.0, None),  # 26
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5402267A/table-1")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE)
# The patent leaves out the minus sign.
out["magnification"] = abs(magnification(lens))
print(json.dumps(out))
