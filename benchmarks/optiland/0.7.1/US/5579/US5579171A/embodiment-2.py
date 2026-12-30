"""Zoom lens, 13 elements, 80 to 195.2 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d11, d14, d24
    1: (3.034, 30.9642, 17.2245, 41.3804),
    2: (43.1505, 1.3584, 6.7138, 41.3807),
}


def rows(d5, d11, d14, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (109.097, 1.7, 1.80518),  # 1
        (62.65, 8.1, 1.62041),
        (-716.0, 0.1, None),
        (132.855, 4.0, 1.51009),
        (607.3523, d5, None),  # 5
        (-300.0, 1.0, 1.78797),
        (53.0, 6.1, 1.7552),
        (-40.0, 0.9, 1.58144),
        (56.331, 4.1, None),
        (-44.35, 1.1, 1.58913),  # 10
        (179.1653, d11, None),
        (155.0, 5.5, 1.62041),
        (-31.792, 0.9, 1.7552),
        (-68.9169, d14, None),
        (INF, 1.5, None),  # 15
        (41.667, 5.3, 1.67025),
        (217.9, 2.0, None),
        (-692.473, 2.0, 1.79504),
        (299.735, 18.5, None),
        (INF, 34.9, None),  # 20
        (-23.344, 2.4, 1.80218),
        (-36.158, 0.2, None),
        (72.0, 5.3, 1.58267),
        (-331.3933, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5579171A/embodiment-2")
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
