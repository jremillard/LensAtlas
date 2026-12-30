"""Catadioptric lithography lens for 248 nm, 5 times smaller, NA 0.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.248  # um
STOP = 13  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 161.9  # of the object

ROWS = [  # radius, thickness, index
    (473.382, 23.0, 1.46799),  # 1
    (171.144, 6.0, None),
    (172.453, 29.0, 1.50855),
    (-246.006, 16.818, None),
    (148.803, 20.0, 1.50855),  # 5
    (-2656.033, 1.0, None),
    (230.632, 16.0, 1.46799),
    (102.96, 30.0, None),
    (-143.364, 18.0, 1.50855),
    (147.73, 223.179, None),  # 10
    (INF, 145.0, 1.50855),
    (INF, 20.0, None),
    (-394.591, -20.0, "mirror"),
    (INF, -72.5, 1.50855),
    (INF, 72.5, "mirror"),  # 15
    (INF, 42.626, None),
    (81.489, 17.0, 1.46799),
    (-1339.728, 7.0, None),
    (-172.194, 11.0, 1.50855),
    (204.909, 4.3, None),  # 20
    (461.579, 23.8, 1.46799),
    (-142.095, 0.2, None),
    (55.322, 18.273, 1.50855),
    (40.925, 3.0, None),
    (53.59, 11.0, 1.46799),  # 25
    (849.726, 17.541, None),  # 26
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5712735A/table-1")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE)
# The patent leaves out the minus sign.
out["magnification"] = abs(magnification(lens))
out["bf"] = focus(lens)
out["na_image"] = None  # this program cannot calculate it
print(json.dumps(out))
