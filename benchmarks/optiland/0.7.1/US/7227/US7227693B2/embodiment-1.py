"""Projection zoom lens, f/1.55 to 1.82. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 18  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d8, d13, d18, d25
    1: (0.288, 0.472, 0.044, 0.028),
    2: (0.134, 0.3, 0.324, 0.074),
}


def rows(d8, d13, d18, d25):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (3.146, 0.169, 1.7725),  # 1
        (9.427, 0.006, None),
        (2.06, 0.079, 1.70154),
        (0.858, 0.201, None),
        (1.857, 0.06, 1.62041),  # 5
        (0.995, 0.279, None),
        (-2.803, 0.062, 1.51633),
        (4.223, d8, None),
        (1.993, 0.212, 1.83481),
        (-3.674, 0.012, None),  # 10
        (1.234, 0.149, 1.834),
        (3.775, 0.053, 1.48749),
        (0.952, d13, None),
        (-2.008, 0.05, 1.51742),
        (-6.818, 0.006, None),  # 15
        (2.042, 0.226, 1.58913),
        (-0.881, 0.052, 1.80518),
        (-1.42, d18, None),
        (1.75, 0.05, 1.62004),
        (1.035, 0.243, None),  # 20
        (-0.727, 0.044, 1.84666),
        (2.142, 0.354, 1.58913),
        (-0.973, 0.007, None),
        (7.154, 0.242, 1.834),
        (-2.297, d25, None),  # 25
        (2.318, 0.238, 1.834),
        (-17.866, 0.321, None),
        (INF, 1.252, 1.5168),
        (INF, 0.0, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7227693B2/embodiment-1")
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
out["image"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
