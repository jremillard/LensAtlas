"""Zoom lens, 8 elements, 36 to 68 mm, f/3.18 to 6. Optiland 0.7.1.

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

POSITIONS = {  # d4, d9, d11, d15
    1: (5.77, 1.3, 11.71, 10.967552),
    2: (4.96, 2.11, 5.4, 26.539364),
    3: (4.13, 2.93, 1.2, 46.083767),
}


def rows(d4, d9, d11, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (23.576, 3.02, 1.62041),  # 1
        (INF, 1.06, None),
        (-26.855, 1.3, 1.76343),
        (21.584, d4, None),
        (31.714, 2.98, 1.80518),  # 5
        (-28.819, 0.1, None),
        (42.035, 3.25, 1.507),
        (-15.715, 1.3, 1.80518),
        (21.544, d9, None),
        (29.905, 3.72, 1.65722),  # 10
        (-22.12, d11, None),
        (-40.694, 2.76, 1.80518),
        (-23.116, 5.36, None),
        (-15.819, 1.5, 1.7725),
        (INF, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4787718A/embodiment-4")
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
