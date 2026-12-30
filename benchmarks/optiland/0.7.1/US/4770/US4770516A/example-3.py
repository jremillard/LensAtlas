"""Camera lens, 9 elements, 100.46 mm, f/2.8. Optiland 0.7.1.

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

POSITIONS = {  # object distance, d11
    1: (INF, 2.0),
    2: (140.63, 32.0),
}


def rows(d11):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (61.428, 4.003, 1.804),  # 1
        (-828.516, 0.15, None),
        (34.419, 4.0, 1.83481),
        (84.536, 4.046, None),
        (1726.841, 1.5, 1.78472),  # 5
        (27.243, 7.784, None),
        (-27.071, 1.8, 1.72825),
        (-92.45, 3.632, 1.834),
        (-34.908, 0.15, None),
        (149.627, 3.777, 1.7725),  # 10
        (-60.691, d11, None),
        (124.956, 3.182, 1.80518),
        (-65.902, 0.485, None),
        (-66.592, 1.5, 1.883),
        (34.039, 23.902, None),  # 15
        (42.722, 3.984, 1.51633),
        (106.221, 40.319885, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4770516A/example-3")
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
out["magnification_2"] = magnification(lens)
print(json.dumps(out))
