"""Copying lens with a variable focal length, 7 elements, 169.66 to 144.29 mm, f/8.9 to 8. Optiland 0.7.1.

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

POSITIONS = {  # object distance, d4, d13
    1: (397.705, 7.819, 219.61563),
    2: (436.617, 20.87, 167.80625),
    3: (447.493, 31.704, 146.1633),
}


def rows(d4, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (61.848, 4.5, 1.60342),  # 1
        (111.271, 2.1, None),
        (-139.911, 2.0, 1.51823),
        (97.205, d4, None),
        (60.049, 5.0, 1.744),  # 5
        (-479.256, 16.12, None),
        (42.664, 6.0, 1.618),
        (-61.681, 1.5, 1.71736),
        (36.749, 28.17, None),
        (-26.593, 2.0, 1.58904),  # 10
        (-57.313, 1.0, None),
        (-106.1, 6.5, 1.72825),
        (-41.97, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5353161A/embodiment-2")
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
out["image_distance_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
out["image_distance_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
lens = build(table, distance=distance)
out["magnification_3"] = magnification(lens)
out["image_distance_3"] = focus(lens)
print(json.dumps(out))
