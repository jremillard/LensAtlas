"""Telecentric lens for magnifications 0.5 to 2, sixth embodiment. Optiland 0.7.1.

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
    1: (32.11, 15.15, 242.79, 138.085),
    2: (83.607, 40.16, 166.75, 137.618),
    3: (123.617, 90.45, 90.45, 123.618),
    4: (137.558, 166.76, 40.08, 83.737),
    5: (138.085, 242.79, 15.15, 32.11),
}


def rows(d6, d10, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (-1000.0, 8.0, 1.6779),  # 1
        (-48.5, 3.0, 1.7495),
        (-105.5, 0.5, None),
        (200.0, 3.0, 1.7495),
        (60.0, 8.0, 1.6779),  # 5
        (-262.0, d6, None),
        (-107.55, 2.0, 1.52682),
        (49.5, 8.0, 1.60717),
        (-49.5, 2.0, 1.52682),
        (107.55, d10, None),  # 10
        (262.0, 8.0, 1.6779),
        (-60.0, 3.0, 1.7495),
        (-200.0, 0.5, None),
        (105.5, 3.0, 1.7495),
        (48.5, 8.0, 1.6779),  # 15
        (1000.0, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5414561A/sixth-embodiment")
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
distance, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_4"] = magnification(lens)
out["image_4"] = focus(lens)
distance, *spaces = POSITIONS[5]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_5"] = magnification(lens)
out["image_5"] = focus(lens)
print(json.dumps(out))
