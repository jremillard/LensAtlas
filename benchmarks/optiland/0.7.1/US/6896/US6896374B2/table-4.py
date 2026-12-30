"""Relay of a projector with a curved mirror, 1:1, table 4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it
DISTANCE = 0.5  # of the object

ROWS = [  # radius, thickness, index
    (INF, 3.0, 1.510452),  # 1
    (INF, 2.54, None),
    (INF, 30.0, 1.518722),
    (INF, 5.0, None),
    (289.85, 16.0, 1.655687),  # 5
    (-97.579, 17.11, None),
    (176.861, 12.3, 1.518722),
    (-132.09, 24.22, None),
    (-1112.0, 15.0, 1.550987),
    (155.641, 14.76, None),  # 10
    (-128.878, -14.76, "mirror"),
    (155.641, -15.0, 1.550987),
    (-1112.0, -24.22, None),
    (-132.09, -12.3, 1.518722),
    (176.861, -17.11, None),  # 15
    (-97.579, -16.0, 1.655687),
    (289.85, -5.0, None),
    (INF, -30.0, 1.518722),
    (INF, -2.54, None),
    (INF, -3.0, 1.510452),  # 20
    (INF, -0.5, None),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6896374B2/table-4")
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
out["image"] = focus(lens)
print(json.dumps(out))
