"""Zoom lens, 11 elements, 5.19 to 49.81 mm, f/1.87. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.26  # no value depends on it

POSITIONS = {  # d5, d10, d13, d21, d23
    1: (1.54, 28.82, 4.19, 0.62, 5.815221),
    2: (28.32, 2.04, 4.81, 0.0, 5.815055),
}


def rows(d5, d10, d13, d21, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (75.79, 2.4, 1.84665),  # 1
        (35.216, 9.73, 1.5168),
        (-281.314, 0.2, None),
        (34.092, 5.61, 1.7725),
        (147.899, d5, None),  # 5
        (-527.962, 1.0, 1.804),
        (8.946, 4.19, None),
        (-60.493, 1.0, 1.51823),
        (9.475, 3.52, 1.84665),
        (27.891, d10, None),  # 10
        (INF, 1.2, None),
        (480.683, 2.78, 1.74399),
        (-40.854, d13, None),
        (12.75, 4.8, 1.60738),
        (-71.065, 0.89, None),  # 15
        (-23.499, 7.49, 1.84665),
        (15.157, 0.73, None),
        (47.588, 2.54, 1.71299),
        (-17.019, 0.4, None),
        (12.029, 2.83, 1.63854),  # 20
        (110.783, d21, None),
        (INF, 5.0, 1.5168),
        (INF, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6320701B1/embodiment-2")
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
print(json.dumps(out))
