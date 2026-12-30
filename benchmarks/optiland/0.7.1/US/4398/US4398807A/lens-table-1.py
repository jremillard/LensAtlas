"""Zoom lens, 12 elements, 75.024 to 150.086 mm, f/3.5. Optiland 0.7.1.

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
    1: (1.85, 24.364, 8.146, 40.165484),
    2: (17.227, 14.502, 2.631, 40.176843),
    3: (28.101, 0.555, 5.706, 40.197734),
}


def rows(d5, d10, d13, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (120.6, 5.1, 1.62041),  # 1
        (-262.5, 0.2, None),
        (98.38, 5.7, 1.62041),
        (-173.84, 1.6, 1.7552),
        (215.5, d5, None),  # 5
        (-163.222, 3.7, 1.7847),
        (-40.083, 1.2, 1.5168),
        (54.0, 3.8, None),
        (-42.0, 1.2, 1.62041),
        (124.706, d10, None),  # 10
        (135.9, 5.3, 1.62041),
        (-30.776, 1.1, 1.7552),
        (-66.99, d13, None),
        (33.75, 4.7, 1.62041),
        (133.032, 1.0, None),  # 15
        (-462.32, 2.1, 1.7552),
        (637.0, 42.0, None),
        (-19.704, 2.0, 1.7495),
        (-28.653, 0.3, None),
        (77.683, 3.9, 1.62588),  # 20
        (-419.799, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4398807A/lens-table-1")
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
