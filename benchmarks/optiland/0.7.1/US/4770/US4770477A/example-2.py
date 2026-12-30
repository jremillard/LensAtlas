"""Lithography lens for 5:1 reduction, NA 0.35, two glasses, example 2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.4047  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 606.10242  # of the object

ROWS = [  # radius, thickness, index
    (-2379.7768, 15.24, 1.469617),  # 1
    (-302.06696, 0.0, None),
    (296.89552, 15.24, 1.469617),
    (-1254.16564, 2.54, None),
    (122.38228, 17.78, 1.469617),  # 5
    (330.49718, 3.16992, None),
    (65.83934, 21.41474, 1.469617),
    (47.92218, 18.69186, None),
    (-179.12334, 7.62, 1.606678),
    (90.87866, 49.05502, None),  # 10
    (-54.49316, 7.62, 1.469617),
    (-65.00876, 2.54, None),
    (616.02366, 31.75, 1.469617),
    (-114.56162, 2.54, None),
    (174.21098, 40.64, 1.469617),  # 15
    (-131.09702, 1.78308, None),
    (-128.88976, 5.08, 1.606678),
    (107.27944, 2.54, None),
    (114.92484, 35.56, 1.469617),
    (-188.29782, 2.54, None),  # 20
    (97.88652, 31.75, 1.469617),
    (-350.18472, 4.79552, None),
    (80.86344, 13.39088, 1.469617),
    (110.78972, 10.46988, None),
    (58.82894, 6.35, 1.469617),  # 25
    (42.2529, 30.58414, None),
    (-57.85866, 3.81, 1.606678),
    (-117.78742, 15.2527, None),  # 28
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4770477A/example-2")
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
out["image"] = focus(lens)
print(json.dumps(out))
