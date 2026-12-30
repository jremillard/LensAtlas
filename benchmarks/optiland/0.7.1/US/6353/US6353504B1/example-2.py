"""Endoscope objective that also works as a magnifier, example 2. Optiland 0.7.1.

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

POSITIONS = {  # object distance, d4, d7, d9
    1: (8.6983, 0.7689, 0.2576, 0.4109),
    2: (1.6727, 0.1137, 1.1375, 0.1862),
}


def rows(d4, d7, d9):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (INF, 0.2476, 1.883),  # 1
        (0.7273, 0.4714, None),
        (22.8131, 0.6022, 1.7292),
        (-2.2319, d4, None),
        (1.5723, 0.3346, 1.4875),  # 5
        (-1.2488, 0.0, None),
        (INF, d7, None),
        (-3.8154, 0.2342, 1.801),
        (1.1588, d9, None),
        (1.8406, 0.5687, 1.713),  # 10
        (-4.4132, 0.0678, None),
        (1.3614, 1.0773, 1.5163),
        (-1.0451, 0.2342, 1.8467),
        (14.9304, 0.0243, None),
        (INF, 0.2409, 1.713),  # 15
        (1.4891, 0.6022, 1.7847),
        (-18.7405, 0.5065, None),
        (INF, 0.2007, 1.5163),
        (INF, 0.0, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6353504B1/example-2")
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
