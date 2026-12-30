"""Endoscope objective that also works as a magnifier, example 1. Optiland 0.7.1.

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

POSITIONS = {  # object distance, d5, d7, d10
    1: (10.4159, 0.8375, 0.224, 0.7827),
    2: (1.391, 0.1382, 1.4271, 0.2789),
}


def rows(d5, d7, d10):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (INF, 0.2352, 1.883),  # 1
        (0.709, 0.7392, None),
        (INF, 0.2352, 1.801),
        (1.3406, 0.793, 1.4875),
        (-1.3406, d5, None),  # 5
        (1.9743, 0.672, 1.4875),
        (-1.9743, d7, None),
        (INF, 0.0, None),
        (INF, 0.2016, 1.755),
        (1.2775, d10, None),  # 10
        (1.5301, 0.5846, 1.62),
        (INF, 0.0672, None),
        (3.196, 0.7258, 1.4875),
        (-0.9583, 0.2352, 1.7859),
        (INF, 0.0672, None),  # 15
        (1.557, 0.7795, 1.4875),
        (-1.557, 0.2352, 1.8467),
        (-7.0392, 0.603, None),
        (INF, 2.0832, 1.5163),
        (INF, 0.0, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6353504B1/example-1")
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
