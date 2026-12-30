"""Zoom lens, 11 elements, 5.15 to 49.43 mm, f/1.87. Optiland 0.7.1.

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
    1: (1.54, 28.82, 5.23, 0.0, 7.028411),
    2: (27.92, 2.44, 4.72, 0.51, 7.031239),
}


def rows(d5, d10, d13, d21, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (75.79, 2.4, 1.84665),  # 1
        (35.216, 9.73, 1.5168),
        (-281.314, 0.2, None),
        (34.092, 5.61, 1.7725),
        (151.397, d5, None),  # 5
        (-189.542, 1.0, 1.8348),
        (10.061, 4.19, None),
        (-46.845, 1.0, 1.60311),
        (9.78, 3.52, 1.84665),
        (34.815, d10, None),  # 10
        (INF, 1.2, None),
        (-227.517, 2.38, 1.84665),
        (-62.754, d13, None),
        (11.745, 3.15, 1.804),
        (-101.48, 0.48, None),  # 15
        (-31.717, 7.36, 1.84665),
        (10.212, 1.95, None),
        (36.137, 2.4, 1.755),
        (-25.279, 2.92, None),
        (11.746, 2.68, 1.60311),  # 20
        (925.271, d21, None),
        (INF, 5.0, 1.5168),
        (INF, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6320701B1/embodiment-1")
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
