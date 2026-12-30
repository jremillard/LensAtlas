"""Zoom lens, 9 elements, 24.507 to 34.2 mm, f/3.5 to 4.5. Optiland 0.7.1.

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

POSITIONS = {  # d8, d18
    1: (19.014, 36.624),
    2: (12.834, 39.259),
    3: (4.973, 43.937),
}


def rows(d8, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (97.236, 3.3, 1.58913),  # 1
        (1802.053, 0.1, None),
        (60.645, 1.2, 1.804),
        (16.748, 7.64, None),
        (-3569.993, 1.2, 1.6779),  # 5
        (48.437, 2.62, None),
        (27.575, 2.74, 1.80518),
        (57.94, d8, None),
        (66.935, 6.02, 1.8061),
        (-92.61, 0.27, None),  # 10
        (18.79, 2.99, 1.8061),
        (58.296, 1.83, None),
        (-64.109, 3.95, 1.84666),
        (20.0, 2.87, None),
        (-89.868, 2.25, 1.50977),  # 15
        (-23.044, 0.27, None),
        (1284.874, 2.2, 1.51633),
        (-26.693, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4142779A/example-4")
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
