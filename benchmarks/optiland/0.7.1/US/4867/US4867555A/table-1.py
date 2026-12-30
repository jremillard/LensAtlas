"""Overhead projector lens, 4 single lenses, 244.96 mm. Optiland 0.7.1.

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

POSITIONS = {  # object distance, d8
    1: (305.3, 2437.921),
    2: (320.3, 1583.302),
    3: (377.5, 725.104),
}


def rows(d8):
    """Surfaces 1 to 8: radius, thickness, index."""
    return [
        (-113.37, 5.0, 1.5111),  # 1
        (-170.5, 1.0, None),
        (90.018, 14.0, 1.5168),
        (3264.7, 92.56, None),
        (248.9, 12.0, 1.62),  # 5
        (-274.58, 10.0, None),
        (-96.024, 5.0, 1.5168),
        (900.0, d8, None),  # 8
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US4867555A/table-1")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f"] = focal_length(lens)
out["f_lens_1"] = focal_length(build(table[0:2]))
out["f_lens_2"] = focal_length(build(table[2:4]))
out["f_lens_3"] = focal_length(build(table[4:6]))
out["f_lens_4"] = focal_length(build(table[6:8]))
lens = build(table, distance=distance)
out["magnification_1"] = magnification(lens)
out["image_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
out["image_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_3"] = magnification(lens)
out["image_3"] = focus(lens)
print(json.dumps(out))
