"""Camera lens, 7 elements, 85 mm, f/1.43. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d2, d6, d14
    1: (INF, 1.0, 17.0, 38.208912),
    2: (2516.6, 1.1732, 13.3628, 41.672912),
    3: (737.29, 1.5505, 5.4428, 49.215712),
}


def rows(d2, d6, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (49.7281, 11.1, 1.7481),  # 1
        (255.5724, d2, None),
        (41.6456, 7.6, 1.80218),
        (63.2919, 4.0, None),
        (147.1509, 2.4, 1.73038),  # 5
        (27.5278, d6, None),
        (54.0728, 3.6, 1.80454),
        (191.9587, 5.3, None),
        (-47.881, 2.0, 1.69895),
        (70.7529, 3.3, None),  # 10
        (-75.9563, 9.9, 1.80218),
        (-52.8729, 0.2, None),
        (88.9017, 7.1, 1.80218),
        (-82.5631, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5627686A/embodiment-1")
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
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_3"] = focus(lens)
out["magnification_3"] = magnification(lens)
print(json.dumps(out))
