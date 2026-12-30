"""Infrared zoom telescope with mirrors and germanium lenses, f = 750 to 3010 mm, F/1.5 to F/6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d6, d8, d10, d12, d13
    1: (613.819, 277.11, 107.703, 11.203, 10.004, 58.081),
    2: (638.988, 245.098, 62.225, 16.599, 9.969, 105.037),
    3: (559.611, 259.858, 39.808, 18.702, 9.965, 189.95),
    4: (524.552, 272.413, 2.705, 20.889, 9.958, 247.502),
}


def rows(d4, d6, d8, d10, d12, d13):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (-1782.818, -625.945, "mirror"),  # 1
        (13177.7, -20.0, 4.003073),
        (-3439.984, 20.0, "mirror"),
        (13177.7, d4, None),
        (1614.909, 20.0, 4.003073),  # 5
        (-3963.493, d6, None),
        (-92.815, 24.0, 4.003073),
        (-98.305, d8, None),
        (105.429, 24.0, 4.003073),
        (227.389, d10, None),  # 10
        (426.239, 20.0, 4.003073),
        (108.985, d12, None),
        (INF, d13, None),
        (49.464, 20.0, 4.003073),
        (65.014, 14.076, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5114238A/table-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material="mirror" if index == "mirror" else IdealMaterial(index) if index else "air",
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
# The patent leaves out the minus sign.
out["f_1"] = abs(focal_length(lens))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = abs(focal_length(lens))
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = abs(focal_length(lens))
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = abs(focal_length(lens))
print(json.dumps(out))
