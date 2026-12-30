"""Telecentric lens for magnifications 0.5 to 2, fifth embodiment. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d6, d10, d16
    1: (90.522, 41.14, 191.71, 141.642),
    2: (141.6, 90.9, 90.9, 141.614),
    3: (141.642, 191.711, 41.14, 90.521),
}


def rows(d6, d10, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (-500.0, 8.0, 1.6779),  # 1
        (-45.7, 3.0, 1.7495),
        (-96.0, 0.5, None),
        (162.5, 3.0, 1.7495),
        (57.3, 8.0, 1.6779),  # 5
        (-400.0, d6, None),
        (-71.7, 2.0, 1.52682),
        (33.0, 8.0, 1.60717),
        (-33.0, 2.0, 1.52682),
        (71.7, d10, None),  # 10
        (400.0, 8.0, 1.6779),
        (-57.3, 3.0, 1.7495),
        (-162.5, 0.5, None),
        (96.0, 3.0, 1.7495),
        (45.7, 8.0, 1.6779),  # 15
        (500.0, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5414561A/fifth-embodiment")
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
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_1"] = magnification(lens)
out["image_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
out["image_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_3"] = magnification(lens)
out["image_3"] = focus(lens)
print(json.dumps(out))
