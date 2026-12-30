"""Telecentric lens for magnifications 0.5 to 2, fourth embodiment. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d5, d9, d14
    1: (130.401, 9.62, 163.427, 182.163),
    2: (182.0, 60.805, 60.805, 182.0),
    3: (182.123, 163.429, 9.5, 130.559),
}


def rows(d5, d9, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (109.0, 10.0, 1.713),  # 1
        (-136.39, 0.4, None),
        (47.4, 18.0, 1.61025),
        (-64.3, 4.0, 1.7495),
        (38.0, d5, None),  # 5
        (-73.0, 2.0, 1.52944),
        (31.5, 10.0, 1.60717),
        (-31.5, 2.0, 1.52944),
        (73.0, d9, None),
        (-38.0, 4.0, 1.7495),  # 10
        (64.3, 18.0, 1.61025),
        (-47.4, 0.4, None),
        (136.39, 10.0, 1.713),
        (-109.0, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5414561A/fourth-embodiment")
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
