"""Endoscope objective that also works as a magnifier, example 4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.05  # no value depends on it

POSITIONS = {  # object distance, d5, d7, d8, d10
    1: (10.5167, 0.7308, 0.2029, 0.125, 0.5463),
    2: (1.4248, 0.097, 0.8366, 0.4419, 0.2295),
}


def rows(d5, d7, d8, d10):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (INF, 0.2375, 1.883),  # 1
        (0.7207, 0.7438, None),
        (INF, 0.2375, 1.7847),
        (1.657, 0.5903, 1.5225),
        (-1.5012, d5, None),  # 5
        (1.9372, 0.5021, 1.5725),
        (-1.9588, d7, None),
        (INF, d8, None),
        (-4.0632, 0.2375, 1.755),
        (1.1789, d10, None),  # 10
        (1.9154, 0.5632, 1.62),
        (-9.1872, 0.0679, None),
        (2.0103, 0.7192, 1.4875),
        (-1.5811, 0.2375, 1.834),
        (-11.5561, 0.0679, None),  # 15
        (2.1307, 0.7531, 1.54),
        (-1.3981, 0.2375, 1.8467),
        (-8.7698, 0.4339, None),
        (INF, 2.1033, 1.5163),
        (INF, 0.0, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6353504B1/example-4")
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
lens = build(table, distance=distance)
out["magnification_1"] = magnification(lens)
out["image_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
out["image_2"] = focus(lens)
print(json.dumps(out))
