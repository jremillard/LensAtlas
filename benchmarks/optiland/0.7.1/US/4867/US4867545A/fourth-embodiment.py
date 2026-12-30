"""Telecentric lens for magnifications around 1, NA 0.1, fourth embodiment. Optiland 0.7.1.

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
    1: (75.97, 7.6, 96.0, 103.14),
    2: (80.55, 60.8, 60.8, 80.55),
    3: (103.14, 96.0, 7.6, 75.97),
}


def rows(d5, d9, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (103.6, 10.0, 1.734),  # 1
        (-154.0, 0.4, None),
        (51.0, 18.0, 1.62),
        (-60.0, 4.0, 1.75),
        (40.6, d5, None),  # 5
        (109.0, 2.0, 1.624),
        (38.0, 10.0, 1.589),
        (-38.0, 2.0, 1.624),
        (-109.0, d9, None),
        (-40.6, 4.0, 1.75),  # 10
        (60.0, 18.0, 1.62),
        (-51.0, 0.4, None),
        (154.0, 10.0, 1.734),
        (-103.6, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4867545A/fourth-embodiment")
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
