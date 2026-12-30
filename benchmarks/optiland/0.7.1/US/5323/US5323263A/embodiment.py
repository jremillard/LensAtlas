"""Off-axis lithography lens with two concave mirrors for 193 nm, NA 0.52. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.193  # um
STOP = 15
EPD = 1.0  # no value depends on it
DISTANCE = 153.0  # of the object

ROWS = [  # radius, thickness, index
    (-173.46, 34.94, 1.56019),  # 1
    (-583.83, 1.32, None),
    (-612.37, 33.81, 1.56019),
    (9348.44, 52.67, None),
    (-428.3, 40.93, 1.50138),  # 5
    (-272.31, 0.07, None),
    (-4463.59, 84.98, 1.50138),
    (-307.47, 366.93, None),
    (INF, -60.0, "mirror"),
    (1564.95, -35.09, 1.56019),  # 10
    (763.73, -349.21, None),
    (1068.8, 349.21, "mirror"),
    (763.73, 35.09, 1.56019),
    (1564.95, 5.5, None),
    (INF, 10.03, None),  # 15
    (-166.48, 22.01, 1.56019),
    (123.58, 6.67, None),
    (433.27, 16.77, 1.50138),
    (-194.82, 0.53, None),
    (130.16, 42.24, 1.50138),  # 20
    (-147.54, 2.9, None),
    (-123.86, 13.9, 1.56019),
    (126.71, 0.06, None),
    (126.8, 42.92, 1.50138),
    (-122.03, 5.95, None),  # 25
    (152.27, 39.66, 1.56019),
    (93.1, 248.96, None),
    (INF, 0.0, "mirror"),
    (1697.31, -42.98, 1.50138),
    (234.64, -0.03, None),  # 30
    (-977.41, -32.13, 1.50138),
    (712.21, -299.77, None),
    (292.38, -22.46, 1.50138),
    (-41452.45, -159.75, None),
    (545.98, 159.75, "mirror"),  # 35
    (-41452.45, 22.46, 1.50138),
    (292.38, 299.77, None),
    (712.21, 32.13, 1.50138),
    (-977.41, 0.03, None),
    (234.64, 42.98, 1.50138),  # 40
    (1697.31, 35.0, None),
    (89.94, 30.38, 1.56019),
    (64.79, 1.94, None),
    (67.58, 41.81, 1.50138),
    (238.06, 0.06, None),  # 45
    (119.03, 7.03, 1.56019),
    (49.97, 1.97, None),
    (48.6, 24.19, 1.50138),
    (371.17, 20.59, None),  # 49
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5323263A/embodiment")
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
out["na_image"] = None  # this program cannot calculate it
print(json.dumps(out))
