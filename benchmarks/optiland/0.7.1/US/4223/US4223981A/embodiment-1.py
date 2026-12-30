"""Zoom lens, 12 elements, 80 to 200 mm, f/4.5. Optiland 0.7.1.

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

POSITIONS = {  # d5, d10, d13, d21
    1: (3.229, 32.195, 19.006, 42.411727),
    2: (28.213, 20.247, 5.97, 42.339518),
    3: (44.014, 1.355, 9.06, 42.172969),
}


def rows(d5, d10, d13, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (131.893, 4.5, 1.56384),  # 1
        (-428.12, 0.1, None),
        (166.732, 7.3, 1.60311),
        (-128.331, 2.0, 1.80518),
        (-1348.93, d5, None),  # 5
        (-280.0, 3.4, 1.7552),
        (-39.0, 0.9, 1.5168),
        (52.182, 4.1, None),
        (-39.47, 1.1, 1.58913),
        (126.118, d10, None),  # 10
        (171.444, 4.15, 1.62041),
        (-33.125, 0.9, 1.7552),
        (-67.765, d13, None),
        (38.04, 5.3, 1.5168),
        (795.392, 1.0, None),  # 15
        (-151.741, 2.0, 1.75692),
        (-582.0, 55.8, None),
        (-23.129, 2.4, 1.713),
        (-39.626, 0.2, None),
        (68.585, 5.3, 1.51823),  # 20
        (-138.19, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4223981A/embodiment-1")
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
print(json.dumps(out))
