"""Converter lens, 11 elements, 82.56 mm, f/2.87. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d11, d21
    1: (INF, 1.0, 44.015),
    2: (982.308, 5.682, 39.333),
}


def rows(d11, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (41.0, 4.6, 1.79631),  # 1
        (197.9, 0.1, None),
        (21.4, 4.7, 1.78797),
        (32.6, 1.0, None),
        (51.0, 1.1, 1.74),  # 5
        (16.2, 13.1, None),
        (-16.5, 1.3, 1.74),
        (-100.0, 5.4, 1.74443),
        (-20.64, 0.1, None),
        (204.3, 3.45, 1.79631),  # 10
        (-49.652, d11, None),
        (133.224, 2.5, 1.59507),
        (-51.185, 0.5, None),
        (-190.941, 1.0, 1.84042),
        (24.05, 0.5, None),  # 15
        (27.742, 4.0, 1.59507),
        (-109.987, 1.5, None),
        (-31.5, 1.0, 1.84042),
        (2854.3, 0.1, None),
        (37.807, 2.5, 1.53172),  # 20
        (111.841, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5627677A/embodiment-3")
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
    return value(lens.paraxial.f2())


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["bf_2"] = focus(lens)
out["magnification_2"] = magnification(lens)
print(json.dumps(out))
