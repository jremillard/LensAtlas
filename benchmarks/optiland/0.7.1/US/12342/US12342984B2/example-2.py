"""Endoscope objective, 6 elements, 1.447 to 1.463 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.072  # no value depends on it

POSITIONS = {  # object distance, d2, d11
    1: (60.0, 0.46428, 0.35271),
    2: (30.0, 0.36632, 0.45067),
}


def rows(d2, d11):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (INF, 0.3, 1.77066),  # 1
        (INF, d2, None),
        (INF, 0.3, 1.79192),
        (0.888, 0.2945, None),
        (6.2538, 0.7075, 1.93429),  # 5
        (-3.2553, 0.0622, None),
        (INF, 0.0, None),
        (INF, 0.4, 1.51825),
        (INF, 0.0979, None),
        (-3.4961, 0.7874, 1.88815),  # 10
        (-1.558, d11, None),
        (12.1963, 1.0302, 1.69979),
        (-1.3299, 0.35, 1.93429),
        (-4.9364, 0.08, None),
        (4.8295, 0.6, 1.59143),  # 15
        (INF, 0.8, 1.51825),
        (INF, 1.3, 1.51825),
        (INF, 0.02, 1.5119),
        (INF, 0.4, 1.6135),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12342984B2/example-2")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
lens = build(table, distance=distance)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["bf_2"] = focus(lens)
print(json.dumps(out))
