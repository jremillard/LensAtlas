"""Lithography lens with a mirror for 248 nm, 1:4, NA 0.52. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 1.0  # no value depends on it
DISTANCE = 79.555  # of the object

ROWS = [  # radius, thickness, index
    (544.104, 29.993, 1.50855),  # 1
    (-690.348, 220.022, None),
    (163.698, 28.363, 1.50855),
    (-1454.029, 0.1, None),
    (479.752, 11.55, 1.50855),  # 5
    (135.085, 70.23, None),
    (-162.959, 9.136, 1.50855),
    (-1100.629, 67.991, None),
    (914.175, 30.0, 1.50855),
    (-168.863, 3.853, None),  # 10
    (-151.767, 20.691, 1.50855),
    (-255.538, 2.0, None),
    (INF, 130.0, 1.50855),
    (INF, 12.0, None),
    (-315.267, -12.0, "mirror"),  # 15
    (INF, -77.0, 1.50855),
    (INF, 77.0, "mirror"),
    (INF, 7.24, None),
    (-210.907, 8.0, 1.50855),
    (-277.733, 0.15, None),  # 20
    (118.648, 12.824, 1.50855),
    (862.345, 0.652, None),
    (74.314, 23.151, 1.50855),
    (55.31, 3.95, None),
    (76.333, 11.187, 1.50855),  # 25
    (-3320.501, 5.0, None),  # 26
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5638218A/example-1")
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
out["magnification"] = abs(magnification(lens))
out["image"] = focus(lens)
print(json.dumps(out))
