"""Telephoto lens, 9 elements, 300 mm, f/4.5. Optiland 0.7.1.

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
    1: (INF, 5.0, 60.005315),
    2: (1905.0, 19.96, 45.045315),
}


def rows(d11, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (86.335, 10.5, 1.497),  # 1
        (-3296.081, 0.7, None),
        (63.593, 8.2, 1.497),
        (149.035, 26.2, None),
        (-3532.739, 3.1, 1.834),  # 5
        (44.276, 1.5, None),
        (36.532, 8.4, 1.497),
        (2666.57, 27.1, None),
        (65.325, 5.7, 1.5927),
        (-29.784, 1.7, 1.804),  # 10
        (263.183, d11, None),
        (-154.129, 2.3, 1.5927),
        (-67.081, 1.0, None),
        (-128.278, 1.8, 1.804),
        (40.136, 27.9, None),  # 15
        (58.678, 3.9, 1.69895),
        (169.667, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4966449A/example-1")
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
