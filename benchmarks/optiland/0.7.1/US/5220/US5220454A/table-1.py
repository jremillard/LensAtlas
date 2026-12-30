"""Catadioptric lithography lens for 248 nm, 5 times smaller, NA 0.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.248  # um
STOP = 19  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 55.0  # of the object

ROWS = [  # radius, thickness, index
    (453.955, 20.0, 1.50855),  # 1
    (-169.744, 3.0, None),
    (-462.348, 29.0, 1.50855),
    (197.498, 331.069, None),
    (3251.302, 20.0, 1.50855),  # 5
    (351.924, 24.484, None),
    (-148.313, 20.0, 1.50855),
    (-145.908, 75.383, None),
    (1165.673, 30.0, 1.50855),
    (-255.389, 4.0, None),  # 10
    (-336.804, 27.0, 1.46799),
    (305.312, 3.0, None),
    (350.192, 31.0, 1.50855),
    (-431.917, 11.987, None),
    (INF, 216.0, 1.50855),  # 15
    (INF, 15.0, None),
    (-204.923, 25.0, 1.50855),
    (-634.284, 4.2, None),
    (-419.364, -4.2, "mirror"),
    (-634.284, -25.0, 1.50855),  # 20
    (-204.923, -15.0, None),
    (INF, -116.0, 1.50855),
    (INF, 98.0, "mirror"),
    (INF, 3.989, None),
    (152.202, 28.0, 1.46799),  # 25
    (-329.93, 5.0, None),
    (-207.876, 17.0, 1.50855),
    (356.057, 0.3, None),
    (200.603, 15.5, 1.46799),
    (-340.783, 0.4, None),  # 30
    (57.413, 25.5, 1.46799),
    (1411.592, 3.0, None),
    (2276.589, 12.9, 1.50855),
    (34.616, 5.412, None),
    (42.071, 27.7, 1.46799),  # 35
    (1437.73, 12.0, None),  # 36
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5220454A/table-1")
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
