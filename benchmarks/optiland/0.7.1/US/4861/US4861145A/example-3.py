"""Zoom lens, 14 elements, 36 to 131 mm, f/4.58 to 5.63. Optiland 0.7.1.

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

POSITIONS = {  # d5, d12, d20, d24, d26
    1: (1.097, 22.412, 5.438, 8.905, 32.795308),
    2: (14.969, 11.579, 2.24, 17.549, 35.62438),
    3: (29.714, 2.538, 1.083, 19.774, 37.882353),
}


def rows(d5, d12, d20, d24, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (148.311, 1.32, 1.84666),  # 1
        (61.973, 6.16, 1.62299),
        (-222.055, 0.2, None),
        (37.155, 4.0, 1.62041),
        (69.283, d5, None),  # 5
        (66.906, 1.32, 1.755),
        (14.857, 6.0, None),
        (-43.768, 1.22, 1.64),
        (203.394, 0.1, None),
        (21.662, 6.0, 1.5927),  # 10
        (-17.542, 1.0, 1.72916),
        (59.207, d12, None),
        (52.349, 2.45, 1.6968),
        (-213.731, 0.21, None),
        (18.574, 3.33, 1.64),  # 15
        (87.93, 1.4, None),
        (-42.002, 3.68, 1.6727),
        (27.167, 1.2, None),
        (98.708, 4.57, 1.5168),
        (-25.829, d20, None),  # 20
        (37.758, 5.0, 1.54072),
        (-23.442, 2.0, None),
        (-18.51, 1.5, 1.834),
        (-71.031, d24, None),
        (-19.923, 2.49, 1.8042),  # 25
        (-27.124, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4861145A/example-3")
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
