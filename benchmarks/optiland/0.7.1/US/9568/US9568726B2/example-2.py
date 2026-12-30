"""Endoscope objective, 6 elements, 0.998 to 0.99 mm, f/6 to 6.02. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.05  # no value depends on it

POSITIONS = {  # d4, d6
    1: (0.3216, 0.7229),
    2: (0.6444, 0.4002),
}


def rows(d4, d6):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (INF, 0.32, 1.883),  # 1
        (0.8291, 0.6274, None),
        (-2.4204, 0.4, 1.883),
        (-4.3174, d4, None),
        (1.5329, 0.48, 1.64769),  # 5
        (1.7898, d6, None),
        (INF, 0.086, None),
        (3.087, 1.16, 1.62004),
        (-3.087, 0.775, None),
        (3.0998, 1.06, 1.58913),  # 10
        (-1.4374, 0.32, 1.92286),
        (-3.7166, 1.0, None),
        (INF, 0.7431, 1.521),
        (INF, 0.5854, None),
        (INF, 0.7, 1.51633),  # 15
        (INF, 0.01, 1.513),
        (INF, 0.5, 1.61062),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9568726B2/example-2")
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
print(json.dumps(out))
