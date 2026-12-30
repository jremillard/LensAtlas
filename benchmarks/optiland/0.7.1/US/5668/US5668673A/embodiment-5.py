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
DISTANCE = 256.414  # of the object

ROWS = [  # radius, thickness, index
    (571.882, 35.0, 1.5089),  # 1
    (-1107.127, 13.569, None),
    (286.383, 38.0, 1.5089),
    (2061.034, 143.443, None),
    (323.826, 20.0, 1.5089),  # 5
    (134.427, 535.0, None),
    (-816.864, -800.0, "mirror"),
    (-435.732, -25.0, 1.5089),
    (-664.126, -96.462, None),
    (231.231, -25.0, 1.5089),  # 10
    (750.143, -107.12, None),
    (-622.742, -59.0, 1.5089),
    (723.951, -616.105, None),
    (259.861, -25.0, 1.5089),
    (891.669, -28.536, None),  # 15
    (537.817, 28.536, "mirror"),
    (891.669, 25.0, 1.5089),
    (259.861, 602.523, None),
    (-1642.894, 12.745, 1.5089),
    (-356.71, 2.0, None),  # 20
    (166.981, 32.465, 1.5089),
    (-4368.603, 0.201, None),
    (188.353, 14.825, 1.5089),
    (489.91, 10.157, None),
    (-401.443, 10.22, 1.5089),  # 25
    (370.153, 3.669, None),
    (1112.37, 53.78, 1.5089),
    (-387.055, 0.1, None),
    (106.932, 70.805, 1.5089),
    (329.2, 0.1, None),  # 30
    (153.221, 12.34, 1.5089),
    (983.363, 10.0, None),  # 32
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5668673A/embodiment-5")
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
