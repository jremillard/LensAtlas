"""Catadioptric lithography lens for 248 nm, 5 times smaller, NA 0.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.248  # um
STOP = 17  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 85.91  # of the object

ROWS = [  # radius, thickness, index
    (-694.027, 23.0, 1.50855),  # 1
    (184.154, 7.0, None),
    (200.697, 29.0, 1.46799),
    (-164.649, 170.247, None),
    (-613.671, 16.0, 1.46799),  # 5
    (177.239, 33.0, None),
    (-91.491, 28.0, 1.46799),
    (-104.633, 154.707, None),
    (852.687, 30.0, 1.50855),
    (-282.186, 80.0, None),  # 10
    (INF, 20.0, 1.50855),
    (INF, 125.0, None),
    (INF, 20.0, 1.50855),
    (INF, 86.0, None),
    (-219.923, 20.0, 1.50855),  # 15
    (-706.69, 5.0, None),
    (-377.539, -5.0, "mirror"),
    (-706.69, -20.0, 1.50855),
    (-219.923, -86.0, None),
    (INF, 80.126, "mirror"),  # 20
    (81.237, 17.0, 1.46799),
    (-4495.256, 4.0, None),
    (-168.107, 12.0, 1.50855),
    (511.018, 5.0, None),
    (-2867.36, 14.0, 1.46799),  # 25
    (-147.91, 1.3, None),
    (45.917, 24.096, 1.50855),
    (30.175, 3.0, None),
    (36.392, 18.0, 1.46799),
    (369.346, 14.381, None),  # 30
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5251070A/table-3")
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
