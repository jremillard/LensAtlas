"""Lithography lens with a concave mirror, 248 nm, NA 0.7, table 2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.2484  # um
STOP = 25
EPD = 1.0  # no value depends on it
DISTANCE = 46.25  # of the object

ROWS = [  # radius, thickness, index
    (-208.3, 11.38, 1.50834),  # 1
    (-498.48, 1.0, None),
    (368.29, 16.3, 1.50834),
    (-173.64, 55.82, None),
    (INF, 66.0, None),  # 5
    (-127.78, 9.7, 1.50834),
    (251.15, 79.28, None),
    (1891.95, 38.73, 1.50834),
    (-160.51, 1.03, None),
    (-2818.18, 15.49, 1.50834),  # 10
    (263.13, 13.96, None),
    (997.93, 29.3, 1.50834),
    (-273.97, 1.0, None),
    (INF, 95.5, 1.50834),
    (INF, -95.5, "mirror"),  # 15
    (INF, -21.1, None),
    (245.27, -15.63, 1.50834),
    (-3216.71, -15.16, None),
    (437.42, 15.16, "mirror"),
    (-3216.71, 15.63, 1.50834),  # 20
    (245.27, 21.1, None),
    (INF, 191.0, 1.50834),
    (INF, 1.0, None),
    (278.04, 24.57, 1.50834),
    (4615.58, 63.39, None),  # 25
    (262.26, 40.81, 1.50834),
    (-620.91, 1.08, None),
    (208.55, 24.75, 1.50834),
    (-2336.21, 6.67, None),
    (-441.28, 15.29, 1.50834),  # 30
    (1144.28, 1.06, None),
    (71.95, 36.07, 1.50834),
    (50.36, 13.64, None),
    (60.47, 53.85, 1.50834),
    (3672.41, 6.34, None),  # 35
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5742436A/table-2")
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
