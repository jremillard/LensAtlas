"""Telephoto lens, 11 elements, 200 mm, f/4.03. Optiland 0.7.1.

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

POSITIONS = {  # object distance, d6, d12
    1: (INF, 22.29075, 29.58233),
    2: (499.08, 47.29075, 4.58233),
}


def rows(d6, d12):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (106.12, 8.1, 1.52),  # 1
        (-244.48, 0.5, None),
        (97.64, 8.5, 1.52),
        (-107.23, 0.7, None),
        (-103.74, 2.4, 1.69895),  # 5
        (1192.6899, d6, None),
        (-110.57, 4.0, 1.72825),
        (-55.67, 2.0, 1.5168),
        (210.74, 2.5, None),
        (-211.96, 2.0, 1.72825),  # 10
        (-97.7, 2.0, 1.5168),
        (53.5071, d12, None),
        (-140.6472, 1.5, 1.59507),
        (84.3489, 5.0, 1.61272),
        (-58.5014, 45.2, None),  # 15
        (99.1934, 6.0, 1.62041),
        (57107.6968, 10.0, None),
        (172.1229, 2.5, 1.77279),
        (79.4832, 65.472626, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5751485A/embodiment-6")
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
