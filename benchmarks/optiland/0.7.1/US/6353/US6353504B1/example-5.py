"""Endoscope objective that also works as a magnifier, example 5. Optiland 0.7.1.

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

POSITIONS = {  # object distance, d6, d9, d17
    1: (8.9224, 0.0584, 1.1039, 0.7745),
    2: (1.7157, 0.4539, 0.0075, 1.4752),
}


def rows(d6, d9, d17):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (INF, 0.2567, 1.883),  # 1
        (0.8036, 0.6125, None),
        (4.3724, 0.6383, 1.8052),
        (-5.4262, 0.5047, None),
        (2.1172, 0.3102, 1.7337),  # 5
        (-2.4221, d6, None),
        (INF, 0.0, None),
        (-5.183, 0.2139, 1.7843),
        (1.4608, d9, None),
        (4.2995, 0.5669, 1.79),  # 10
        (-2.7028, 0.0687, None),
        (1.9142, 0.984, 1.6173),
        (-1.8804, 0.2139, 1.7985),
        (4.4384, 0.1362, None),
        (-29.9828, 0.1925, 1.883),  # 15
        (2.3651, 0.5776, 1.6237),
        (-24.7677, d17, None),
        (INF, 0.2059, 1.5163),
        (INF, 0.0, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6353504B1/example-5")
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
