"""Catadioptric lithography lens for 248 nm, 4 times smaller, NA 0.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.248  # um
STOP = 11  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 400.975  # of the object

ROWS = [  # radius, thickness, index
    (3191.354, 33.0, 1.508385),  # 1
    (-448.984, 15.428, None),
    (223.181, 64.645, 1.508385),
    (-4151.509, 12.219, None),
    (11253.765, 49.299, 1.508385),  # 5
    (461.799, 16.133, None),
    (-1336.016, 48.239, 1.508385),
    (158.062, 281.551, None),
    (-312.94, 20.065, 1.508385),
    (-441.735, 538.318, None),  # 10
    (-919.752, -538.318, "mirror"),
    (-441.735, -20.065, 1.508385),
    (-312.94, -247.755, None),
    (-132.399, -22.942, 1.508385),
    (-127.754, -104.702, None),  # 15
    (134.695, -14.42, 1.508385),
    (11180.397, -23.49, None),
    (160.735, -29.211, 1.508385),
    (163.686, -0.1, None),
    (1939.06, -37.447, 1.508385),  # 20
    (239.738, -905.619, None),
    (1073.545, 806.574, "mirror"),
    (89.424, 16.314, 1.508385),
    (82.394, 13.739, None),
    (612.232, 15.0, 1.508385),  # 25
    (-1320.781, 0.1, None),
    (86.666, 25.509, 1.508385),
    (-1224.142, 4.77, None),
    (-224.139, 36.31, 1.508385),
    (-236.345, 0.589, None),  # 30
    (165.225, 24.171, 1.508385),
    (43423.922, 15.0, None),  # 32
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5668673A/embodiment-12")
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
out["magnification"] = magnification(lens)
out["bf"] = focus(lens)
out["na_image"] = None  # this program cannot calculate it
print(json.dumps(out))
