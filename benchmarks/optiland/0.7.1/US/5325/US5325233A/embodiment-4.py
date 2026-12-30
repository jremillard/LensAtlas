"""Zoom lens, 12 elements, 82 to 196 mm, f/4.6 to 5.7. Optiland 0.7.1.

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

POSITIONS = {  # d5, d9, d13, d18, d22
    1: (1.4756, 10.6218, 17.0111, 23.9488, 42.127126),
    2: (18.5672, 11.4764, 7.9263, 15.0875, 59.220632),
    3: (34.308, 13.9052, 3.0814, 1.7628, 74.963202),
}


def rows(d5, d9, d13, d18, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (114.67, 3.0, 1.5168),  # 1
        (506.941, 0.1, None),
        (52.669, 2.0, 1.80518),
        (35.719, 5.5, 1.5168),
        (-1600.095, d5, None),  # 5
        (-376.167, 1.5, 1.7481),
        (22.853, 1.0, None),
        (23.243, 3.0, 1.68893),
        (61.485, d9, None),
        (-29.889, 1.5, 1.79631),  # 10
        (-170.288, 0.5, None),
        (INF, 2.0, 1.80458),
        (-68.957, d13, None),
        (183.64, 3.5, 1.56384),
        (-37.143, 0.2, None),  # 15
        (56.506, 5.0, 1.6228),
        (-25.791, 1.7, 1.79504),
        (-180.105, d18, None),
        (75.787, 3.0, 1.69911),
        (-75.959, 1.5, None),  # 20
        (-76.242, 1.5, 1.77279),
        (26.698, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5325233A/embodiment-4")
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
