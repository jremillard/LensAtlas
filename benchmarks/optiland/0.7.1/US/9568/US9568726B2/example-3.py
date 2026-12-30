"""Endoscope objective, 6 elements, 1.087 to 1.075 mm, f/6.09 to 6.11. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.054  # no value depends on it

POSITIONS = {  # d4, d6
    1: (0.2014, 0.7521),
    2: (0.5257, 0.428),
}


def rows(d4, d6):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (INF, 0.3185, 1.883),  # 1
        (0.8075, 0.7856, None),
        (-1.4551, 0.4706, 1.883),
        (-1.7058, d4, None),
        (1.2793, 0.54, 1.883),  # 5
        (1.284, d6, None),
        (INF, 0.1911, None),
        (2.8681, 0.695, 1.48749),
        (-3.3606, 0.7488, None),
        (2.0631, 1.27, 1.48749),  # 10
        (-1.3083, 0.425, 1.92286),
        (-2.7838, 0.19, None),
        (INF, 0.6, 1.521),
        (INF, 1.2918, None),
        (INF, 0.5, 1.51633),  # 15
        (INF, 0.01, 1.513),
        (INF, 0.5, 1.61062),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9568726B2/example-3")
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
