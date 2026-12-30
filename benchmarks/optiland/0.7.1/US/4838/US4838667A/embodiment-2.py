"""Projection zoom lens for microfilm, 37.1 to 46 mm, 8 lenses. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 1.0  # no value depends on it

POSITIONS = {  # d10, d15
    1: (8.5, 16.5),
    2: (12.227, 9.28),
    3: (15.975, 3.447),
}


def rows(d10, d15):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (INF, 0.0, None),  # 1
        (28.414, 2.5, 1.7545),
        (-329.436, 2.8, None),
        (-20.906, 2.95, 1.683),
        (35.6, 3.7, None),  # 5
        (292.812, 3.0, 1.6968),
        (-20.642, 0.4, None),
        (69.948, 1.0, 1.67339),
        (21.906, 3.2, 1.60311),
        (-77.765, d10, None),  # 10
        (-24.486, 2.6, 1.80518),
        (-20.163, 5.8, None),
        (-19.926, 1.25, 1.72),
        (32.432, 2.7, 1.66608),
        (-108.543, d15, None),  # 15
        (INF, 3.0, 1.5),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4838667A/embodiment-2")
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
