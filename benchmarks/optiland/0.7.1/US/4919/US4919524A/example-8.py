"""Copying zoom lens, -2 to -0.5 times, 8 lenses. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d2, d8, d9, d15, d17
    1: (240.012, 11.796, 1.611, 4.436, 8.971, 528.298),
    2: (384.155, 0.497, 12.91, 12.91, 0.497, 384.155),
    3: (528.298, 8.971, 4.436, 1.611, 11.796, 240.012),
}


def rows(d2, d8, d9, d15, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (-107.809, 3.098, 1.51742),  # 1
        (-348.448, d2, None),
        (88.6, 16.346, 1.7859),
        (-138.582, 2.625, None),
        (-117.228, 9.532, 1.62004),  # 5
        (66.746, 3.751, None),
        (210.644, 3.512, 1.6485),
        (-288.813, d8, None),
        (INF, d9, None),
        (288.813, 3.512, 1.6485),  # 10
        (-210.644, 3.751, None),
        (-66.746, 9.532, 1.62004),
        (117.228, 2.625, None),
        (138.582, 16.346, 1.7859),
        (-88.6, d15, None),  # 15
        (348.448, 3.098, 1.51742),
        (107.809, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4919524A/example-8")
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
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
lens = build(table, distance=distance)
out["magnification_3"] = magnification(lens)
out["image_3"] = focus(lens)
print(json.dumps(out))
