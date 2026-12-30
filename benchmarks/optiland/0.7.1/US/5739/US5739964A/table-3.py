"""Wynne-Dyson projection system for flat panel displays, same size, NA 0.18. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.436  # um
STOP = 8
EPD = 1.0  # no value depends on it
DISTANCE = 10.3763  # of the object

ROWS = [  # radius, thickness, index
    (INF, 7.0, 1.665399),  # 1
    (1999.9997, 1.0, None),
    (1999.9997, 6.0, 1.665399),
    (INF, 112.0661, 1.665399),
    (INF, 23.5396, 1.529857),  # 5
    (-127.2866, 143.5363, 1.672503),
    (-281.3477, 727.0806, None),
    (-1008.2385, -727.0806, "mirror"),
    (-281.3477, -143.5363, 1.672503),
    (-127.2866, -23.5396, 1.529857),  # 10
    (INF, -100.1653, 1.665399),
    (INF, -4.0, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5739964A/table-3")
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
print(json.dumps(out))
