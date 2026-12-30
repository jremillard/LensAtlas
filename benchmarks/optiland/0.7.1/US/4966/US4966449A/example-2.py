"""Telephoto lens, 9 elements, 400 mm, f/5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d11, d17
    1: (INF, 4.7, 78.224347),
    2: (2552.5, 31.53, 51.394347),
}


def rows(d11, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (97.419, 10.6, 1.497),  # 1
        (INF, 0.8, None),
        (88.86, 7.2, 1.497),
        (192.038, 35.1, None),
        (-1334.632, 3.5, 1.8061),  # 5
        (72.926, 2.0, None),
        (61.327, 5.6, 1.497),
        (265.074, 53.4, None),
        (72.591, 4.2, 1.5927),
        (-45.428, 2.1, 1.804),  # 10
        (193.949, d11, None),
        (-3804.516, 2.8, 1.5927),
        (-57.441, 3.6, None),
        (-55.952, 2.2, 1.804),
        (68.333, 28.28, None),  # 15
        (81.332, 3.2, 1.64769),
        (327.683, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4966449A/example-2")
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
out["image_2"] = focus(lens)
out["magnification_2"] = magnification(lens)
print(json.dumps(out))
