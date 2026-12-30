"""Projection zoom lens for microfilm, 26.2 to 46 mm, F/5.4, 8 lenses. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d7, d16
    1: (0.5, 0.018, 43.3),
    2: (2.408, 5.579, 36.808),
    3: (12.533, 9.514, 30.008),
}


def rows(d6, d7, d16):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (745.1, 2.8, 1.67),  # 1
        (-88.5, 0.1, None),
        (-226.3, 1.3, 1.744),
        (17.7, 6.1, None),
        (21.9, 2.2, 1.8052),  # 5
        (32.8, d6, None),
        (INF, d7, None),
        (27.2, 3.1, 1.5891),
        (-36.4, 0.9, 1.7006),
        (-85.9, 0.07, None),  # 10
        (18.3, 2.2, 1.72),
        (63.2, 3.4, None),
        (-58.0, 3.0, 1.7006),
        (14.6, 2.4, None),
        (171.8, 2.0, 1.744),  # 15
        (-25.4, d16, None),
        (INF, 3.0, 1.52),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4909615A/embodiment-1")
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


def focal_length(lens):
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["image_1"] = None  # this program cannot calculate it
out["image_2"] = None  # this program cannot calculate it
out["image_3"] = None  # this program cannot calculate it
print(json.dumps(out))
