"""Lithography lens with a concave mirror, 248 nm, NA 0.7, table 1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.2484  # um
STOP = 23
EPD = 1.0  # no value depends on it
DISTANCE = 46.25  # of the object

ROWS = [  # radius, thickness, index
    (-210.36, 13.36, 1.50834),  # 1
    (-510.81, 1.0, None),
    (360.18, 16.63, 1.50834),
    (-174.55, 55.17, None),
    (INF, 66.0, None),  # 5
    (-133.61, 9.7, 1.50834),
    (274.4, 85.1, None),
    (2016.25, 41.88, 1.50834),
    (-173.29, 1.04, None),
    (INF, 15.6, 1.50834),  # 10
    (251.7, 14.8, None),
    (1004.4, 28.71, 1.50834),
    (-282.11, 1.01, None),
    (INF, 95.5, 1.50834),
    (INF, -95.5, "mirror"),  # 15
    (INF, -18.47, None),
    (280.11, -16.14, 1.50834),
    (-1577.8, -16.1, None),
    (455.9, 16.1, "mirror"),
    (-1578.0, 16.14, 1.50834),  # 20
    (280.11, 18.47, None),
    (INF, 191.0, 1.50834),
    (INF, 16.08, None),
    (269.14, 26.98, 1.50834),
    (12084.0, 44.08, None),  # 25
    (360.03, 40.86, 1.50834),
    (-596.96, 1.01, None),
    (208.82, 26.7, 1.50834),
    (-2124.5, 7.08, None),
    (-436.19, 24.52, 1.50834),  # 30
    (1966.2, 1.01, None),
    (72.921, 35.53, 1.50834),
    (51.743, 9.02, None),
    (64.826, 59.68, 1.50834),
    (2727.0, 6.36, None),  # 35
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5742436A/table-1")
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
